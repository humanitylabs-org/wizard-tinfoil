"""The Runtipi recipe (runtipi/config.json), as the App Manager reads it on install and update."""
import json
import pathlib
import unittest

CONFIG = json.loads((pathlib.Path(__file__).resolve().parents[1] / 'runtipi' / 'config.json').read_text())


class RecipeTest(unittest.TestCase):
    def test_a_box_without_a_hermes_dashboard_can_install_and_update(self):
        # wizard-tinfoil#50: Runtipi refuses a required field with no value and no default ("Variable Hermes Agent
        # dashboard password is required"). A box with host Hermes and no Hermes Agent app has no dashboard password,
        # so the field defaults to empty; a Hermes Agent app's (or alongside) password still fills it first.
        field = next(f for f in CONFIG['form_fields'] if f['env_variable'] == 'HERMES_DASHBOARD_BASIC_AUTH_PASSWORD')
        self.assertTrue(field['required'])   # the App Manager shares the Hermes Agent password only into required fields
        self.assertEqual(field['default'], '')
        for f in CONFIG['form_fields']:
            if f.get('required') and f.get('type') != 'random':
                self.assertIn('default', f, f['env_variable'])

    def test_runtipi_never_opens_the_key_folder_to_everyone(self):
        # wizard-tinfoil#50: without it Runtipi runs a+rwx over app-data (the key's volume included) on every update.
        self.assertIs(CONFIG['private_data'], True)


if __name__ == '__main__':
    unittest.main()
