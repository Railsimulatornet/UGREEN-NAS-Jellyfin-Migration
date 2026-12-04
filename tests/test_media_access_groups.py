import shutil
import subprocess
import unittest
from pathlib import Path


@unittest.skipUnless(shutil.which('bash'), 'Bash is required')
class MediaAccessGroupTests(unittest.TestCase):
    def test_no_extra_groups_means_no_docker_arguments(self):
        path = Path(__file__).parents[1] / 'UGREEN-NAS-Jellyfin-Migration-v1.0.1/start.sh'
        text = path.read_text(encoding='utf-8')
        function = text.split('\nsupplementary_groups() {', 1)[1].split('\ntest_container_access_one()', 1)[0]
        cmd = 'supplementary_groups() {' + function
        cmd += '\nJELLYFIN_GID=1000\nJELLYFIN_GROUPS=1000\nbuild_group_add_args'
        result = subprocess.run(['bash'], input=cmd, text=True, capture_output=True, check=True, timeout=10)
        self.assertEqual(result.stdout, '')


if __name__ == '__main__':
    unittest.main()
