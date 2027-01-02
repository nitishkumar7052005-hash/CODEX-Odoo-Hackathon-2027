# PashuMitra (Odoo 19)
1. Copy the `pashumitra` folder into your addons path.
2. Restart Odoo: `./odoo-bin -c odoo.conf -u base`
3. Enable developer mode, Apps > Update Apps List, search PashuMitra, Activate.

Not included: migration of existing MySQL data, the REST API endpoints, and the old HTML/CSS design.
Owners use Contacts (res.partner). Billing is a custom model, not Odoo Accounting.
