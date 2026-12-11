from assistant.actions import validate
import pytest
def test_allowlist(): assert validate({'type':'pause'})['type']=='pause'
def test_reject_arbitrary():
 with pytest.raises(ValueError): validate({'type':'run_shell'})
def test_config_requires_params():
 with pytest.raises(ValueError): validate({'type':'configure'})
