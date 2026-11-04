import os
import unittest

from gdo.base.Application import Application
from gdo.base.ModuleLoader import ModuleLoader
from gdo.silly_post.module_silly_post import module_silly_post
from gdotest.TestUtil import cli_plug, reinstall_module, cli_gizmore, GDOTestCase, WebPlug, install_module, web_plug


class module_silly_post_Test(GDOTestCase):

    async def asyncSetUp(self):
        await super().asyncSetUp()
        Application.init(os.path.dirname(__file__ + "/../../../../"))
        loader = ModuleLoader.instance()
        install_module('silly_post')
        loader.load_modules_db(True)
        WebPlug.COOKIES = {}
        Application.init_cli()
        loader.init_modules(True, True)
        loader.init_cli()

    def test_00_reinstall(self):
        reinstall_module('silly_post')
        self.assertIs(type(module_silly_post.instance()), module_silly_post, "Cannot re-install module silly_post.")

    def test_03_overview_cli(self):
        giz =  cli_gizmore()
        out = cli_plug(giz, "$silly_post.overview")
        self.assertIsNotNone(out, '$silly_post.overview does not work.')

    def test_02_overview_web(self):
        giz =  cli_gizmore()
        out = web_plug("silly_post.overview.html")
        self.assertIsNotNone(out, 'silly_post.overview.html does not work.')


if __name__ == '__main__':
    unittest.main()
