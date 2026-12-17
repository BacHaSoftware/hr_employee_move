from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestEmployeeMove(TransactionCase):
    def test_department_transfer_records_old_and_new_departments(self):
        old = self.env['hr.department'].create({'name': 'Market Old Department'})
        new = self.env['hr.department'].create({'name': 'Market New Department'})
        employee = self.env['hr.employee'].create({
            'name': 'Market Transfer Employee', 'department_id': old.id,
        })
        employee.write({'department_id': new.id})
        moves = self.env['department.move'].search([('employee_id', '=', employee.id)])
        self.assertEqual(len(moves), 1)
        self.assertEqual(moves.old_department, old)
        self.assertEqual(moves.new_department, new)

    def test_intern_promotion_records_upgrade(self):
        intern_job = self.env['hr.job'].create({'name': 'Market Intern', 'job_type': 'intern'})
        employee_job = self.env['hr.job'].create({'name': 'Market Employee', 'job_type': 'non_intern'})
        employee = self.env['hr.employee'].create({
            'name': 'Market Promoted Intern', 'job_id': intern_job.id,
        })
        employee.write({'job_id': employee_job.id})
        self.assertEqual(self.env['intern.upgrade'].search_count([('intern_id', '=', employee.id)]), 1)

    def test_department_employee_count(self):
        department = self.env['hr.department'].create({'name': 'Market Count Department'})
        freelancer = self.env['hr.employee.type'].create({'name': 'Freelancer'})
        self.env['hr.employee'].create({
            'name': 'Market Count Employee',
            'department_id': department.id,
            'employee_type_id': self.env.ref('hr.contract_type_employee').id,
        })
        self.env['hr.employee'].create({
            'name': 'Market Freelancer',
            'department_id': department.id,
            'employee_type_id': freelancer.id,
        })
        self.assertEqual(department.employee_at_date, 2)

    def test_department_count_with_date_filter_without_resignation_addon(self):
        department = self.env['hr.department'].create({'name': 'Market Filter Department'})
        self.assertEqual(department.with_context(filter_date='2026-01-01').employee_at_date, 0)
