import pytest

from jpybase import ServiceProvider

class TestProvider:

    def test_service_provider_boot(self):

        provider = ServiceProvider()
        
        
        assert callable(provider, 'boot')


    

