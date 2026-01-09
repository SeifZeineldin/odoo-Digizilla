/** @odoo-module **/

import { patch } from "@web/core/utils/patch";
import { FormController } from "@web/views/form/form_controller";
import { onMounted, onPatched } from "@odoo/owl";

/**
 * الحل الأول (الموصى به): 
 * Patch الـ setup method لتعديل activeActions
 * 
 * هذا الحل يعمل عن طريق تعديل الـ props.activeActions
 * الذي يتحكم في الأزرار المعروضة في الـ Control Panel
 */
patch(FormController.prototype, {
    setup() {
        super.setup(...arguments);
        console.log("ion function") ;
        if (this.props.resModel === 'digizilla.record') {
            // تعديل الـ activeActions لإخفاء زر Create
            if (this.props.archInfo.activeActions) {
                this.props.archInfo.activeActions.create = false;
            }
            const hideCreateButton = () => {
                const buttons = document.querySelectorAll('.o_control_panel button.o_form_button_create, .o_cp_buttons button[data-hotkey="c"]');
                
                buttons.forEach(btn => {
                    console.log("Found button, hiding:", btn);
                    btn.style.display = 'none';
                });
                
               
            };
            
            onMounted(() => {
                console.log("Component mounted");
                setTimeout(hideCreateButton, 100);
            });
            
            onPatched(() => {
                console.log("Component patched");
                hideCreateButton();
            });
        }
    }});





