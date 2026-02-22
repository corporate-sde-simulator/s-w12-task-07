import pytest, os

class TestPostmortem:
    @pytest.fixture
    def postmortem(self):
        path = os.path.join(os.path.dirname(__file__), '..', 'src', 'postmortem_template.md')
        with open(path) as f: return f.read()

    def test_no_todos_remaining(self, postmortem):
        todo_count = postmortem.count('TODO')
        assert todo_count == 0, f'{todo_count} TODO items still need to be filled in'

    def test_has_action_items(self, postmortem):
        assert 'Action Items' in postmortem
        lines = postmortem.split('\n')
        action_lines = [l for l in lines if l.strip().startswith('|') and 'TODO' not in l and 'Action' not in l and '---' not in l and '#' not in l]
        assert len(action_lines) >= 3, 'Need at least 3 action items'

    def test_has_timeline(self, postmortem):
        assert '14:32:01' in postmortem, 'Timeline should include incident start time'

    def test_has_root_cause(self, postmortem):
        assert 'Root Cause' in postmortem
        rc_section = postmortem.split('## Root Cause')[1].split('##')[0]
        assert len(rc_section.strip()) > 50, 'Root cause needs more detail'
