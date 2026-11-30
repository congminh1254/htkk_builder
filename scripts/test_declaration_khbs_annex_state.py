"""KHBS annex state after the bổ sung input (01CNKD-annex13-khbs-Q3-2026, run 46309326942: the export had no PLuc).

declarationKhbsAnnexStateMask is value-free: whether WinSettings.DicSheet and ToKhaiInfo.SheetInfos hold the plan's first annex and
whether its spread sheet is shown, read once after a bổ sung round's input. It never changes what a case needs to pass.
"""
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).parent
DRIVER = (ROOT / 'HtkkDeclarationKhbs.cs').read_text(encoding='utf-8')
REGISTRY = json.loads((ROOT / 'htkk-native-automation-registry.json').read_text(encoding='utf-8'))


def method(name):
    start = DRIVER.index(name)
    return DRIVER[start:DRIVER.index('\n }\n', start)]


class KhbsAnnexState(unittest.TestCase):
    def test_field_is_registered_bounded_and_emitted(self):
        self.assertIn('declarationKhbsAnnexStateMask', REGISTRY['keys'])
        self.assertEqual(REGISTRY['resultFields']['declarationKhbsAnnexStateMask'],
                         {'kind': 'integer', 'default': 0, 'minimum': 0, 'maximum': 1023, 'activeModes': ['declaration-amendment-khbs-inspect']})
        body = method('private string DeclarationKhbsJson(){')
        self.assertIn('"declarationKhbsEntryLengths","declarationKhbsAnnexStateMask"};', body)
        self.assertIn('declarationKhbsEntryLengths,declarationKhbsAnnexStateMask};', body)

    def test_read_once_after_a_bonus_round_input_of_a_plan_with_annexes_and_never_a_value(self):
        self.assertIn('declarationKhbsStepMask|=declarationKhbsRound==0?1:16;declarationKhbsClock=null;ObserveDeclarationKhbsAnnexState();', DRIVER)
        body = method('private void ObserveDeclarationKhbsAnnexState(){')
        self.assertIn('if(plan==null||plan.Annexes.Length==0||declarationKhbsRound<1)return;', body)
        self.assertIn('Global("DicSheet")', body)
        self.assertIn('Annex12Property(Global("ToKhaiInfo"),"SheetInfos")', body)
        # Every read is guarded and becomes a bit; nothing is clicked, typed or recorded as text.
        self.assertIn('catch(Exception){mask|=512;}', body)
        for forbidden in ('SendKeys', 'PerformClick', 'Record()', 'Set(', '.Text'):
            self.assertNotIn(forbidden, body)


if __name__ == '__main__':
    unittest.main()
