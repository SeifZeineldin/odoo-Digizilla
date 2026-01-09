# -*- coding: utf-8 -*-

from odoo import models, fields, api

class Digizilla(models.Model):

    _name = 'digizilla.record'
    

    _description = 'Digizilla Management'
    

    _inherit = ['mail.thread', 'mail.activity.mixin']
    

    _order = 'joining_date desc, name'
    
    # ===========================================
    # Fields Definition 
    # ===========================================

    name = fields.Char(
        string='Name',
        required=True,
        tracking=True,
        help='Full name of the person'
    )
    
    gender = fields.Selection(
        selection=[
            ('male', 'Male'),
            ('female', 'Female'),
            ('other', 'Other'),
        ],
        string='Gender',
        tracking=True
    )
    

    country_id = fields.Many2one(
        'res.country',
        string='Country',
        tracking=True
    )
    
    joining_date = fields.Date(
        string='Joining Date',
        default=fields.Date.today,  
        tracking=True
    )
    

    tag_ids = fields.Many2many(
        'digizilla.tag',
        string='Tags',
        tracking=True
    )
    

    customer_ids = fields.Many2many(
        'res.partner',
        'digizilla_partner_rel',  
        'digizilla_id',           
        'partner_id',             
        string='Customers',
        tracking=True
    )

    
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company,  
        tracking=True
    )
    
    notes = fields.Text(
        string='Notes',
        tracking=True
    )
    
    comments = fields.Char(
        string='Comments',
        tracking=True
    )
    
    color = fields.Integer(
        string='Color',
        default=0,
        help='Color index for kanban view'
    )
    
    active = fields.Boolean(
        string='Active',
        default=True,
        help='Set to false to archive the record without deleting it'
    )
    
    # ===========================================
    # Computed Fields (optional - للتوضيح)
    # ===========================================
    
    
    customer_count = fields.Integer(
        string='Customer Count',
        compute='_compute_customer_count',
        store=True  
    )
    
    @api.depends('customer_ids')
    def _compute_customer_count(self):

        for record in self:
            record.customer_count = len(record.customer_ids)
    

    def action_debug_customer_display(self):
        """تصحيح مشكلة عرض العملاء"""
        self.ensure_one()
        
        # جلب العملاء المرتبطين
        customers = self.customer_ids
        
        # عرض popup بالمعلومات
        message = f"""
        <h3>Debug Information</h3>
        <b>Record:</b> {self.name}<br/>
        <b>Customer Count (computed):</b> {self.customer_count}<br/>
        <b>Customer Count (actual):</b> {len(customers)}<br/>
        <b>Customer IDs:</b> {customers.ids}<br/>
        <b>Customer Names:</b> {', '.join(customers.mapped('name'))}<br/>
        <hr/>
        <b>SQL Query:</b><br/>
        SELECT * FROM digizilla_partner_rel WHERE digizilla_id = {self.id};
        """
        
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Customer Debug Info',
                'message': message,
                'sticky': True,
                'type': 'info'
            }
        }
    @api.constrains('joining_date')
    def _check_joining_date(self):

        from datetime import date
        for record in self:
            if record.joining_date and record.joining_date > date.today():
                raise models.ValidationError(
                    'Joining date cannot be in the future!'
                )
    

    def name_get(self):

        result = []
        for record in self:
            name = f"{record.name}"
            if record.company_id:
                name += f" ({record.company_id.name})"
            result.append((record.id, name))
        return result


# ===========================================
# Tag Model (Helper model)
# ===========================================

class DigizillaTag(models.Model):

    _name = 'digizilla.tag'
    _description = 'Digizilla Tags'
    
    name = fields.Char(
        string='Tag Name',
        required=True
    )
    
    digizilla_ids = fields.Many2many(
        'digizilla.record',
        string='Digizilla Records'
    )
    
    _sql_constraints = [
        ('name_unique', 'UNIQUE(name)', 'Tag name must be unique!')
    ]