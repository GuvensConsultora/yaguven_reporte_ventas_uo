# -*- coding: utf-8 -*-
from odoo import models


class ReportVentasUo(models.AbstractModel):
    """PDF del sistema anterior: Unidad Operativa | venta neta sin IVA. Los datos los arma el
    asistente y llegan por `data`."""
    _name = 'report.yaguven_reporte_ventas_uo.ventas_uo_doc'
    _description = 'Reporte Ventas por Unidad Operativa (PDF)'

    def _get_report_values(self, docids, data=None):
        data = data or {}
        return {
            'doc_ids': docids,
            'doc_model': 'yaguven.reporte.ventas.uo.wizard',
            'docs': self.env['yaguven.reporte.ventas.uo.wizard'].browse(docids),
            'date_from': data.get('date_from', ''),
            'date_to': data.get('date_to', ''),
            'company_name': data.get('company_name', ''),
            'filas': data.get('filas', []),
            'total': data.get('total', 0.0),
        }
