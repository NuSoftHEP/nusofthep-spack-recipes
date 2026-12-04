# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack import *
from spack.package import *
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.fnal_art.packages.fnal_github_package.package import *


class Nuevdb(CMakePackage, FnalGithubPackage):
    """Nuevdb"""

    repo = "NuSoftHEP/nuevdb"
    git = "https://github.com/%s" % repo
    license("Apache-2.0")
    version_patterns = ["v1_08_01", "1.09.03"]

    version("develop", branch="develop", get_full_repo=True)
    version("1.10.01", sha256="e48de59beb70c65779c9f7117b54942164282cbbb0872176f728694d3a331b7e")
    version("1.10.00", sha256="bc3b24c34b9b07501161edc4bbbf78e48372d619121d16f5e1b891b3bfd48c13")
    version("1.09.15", sha256="d4a5db9f8f93f221f2a55e34c1cd38a4f392bbe9be08dc57b4e181244cfdcdbe")
    version("1.09.14", sha256="e791e5e898b169cd5d5fe684baeb39b050f23e0dd61f88a5affd6d00047e7cf3")
    version("1.09.13", sha256="f76cd0da13c7200a5b79c79a74e0c325dffd99fce5a26af10a24a7395ccc6678")
    version("1.09.12", sha256="a5905f421aebbb9db76cf645fa42bbb1b6b6d0ed2982350297f31623c82bfc5b")
    version("1.09.11", sha256="047b657d45613f514fbe1c05fe0c1fa0d6ffd5006c7c81c978932b6c277f8da6")
    version("1.09.10", sha256="ea6daafd2faaa5160b7b85253fec422408c0a37c1fef6cc408b273df1fb28ff7")
    version("1.09.09", sha256="cd9d87f2dbb050e5f8fc0d23a6b955763003a58d78a50e036a0b73072934064d")
    version("1.09.08", sha256="bc949e57ecc9a1658606decd884dc736fa130539d746211231d9b9a60a18a745")

    cxxstd_variant("17", "20", default="17")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cetmodules", type="build")

    depends_on("art")
    depends_on("art-root-io")
    depends_on("boost+date_time")
    depends_on("cetlib")
    depends_on("cetlib-except")
    depends_on("libwda")
    depends_on("nusimdata")
    depends_on("postgresql")
    depends_on("root")

    with when("@:1.09.07"):
        depends_on("canvas-root-io")
        depends_on("boost +filesystem +regex +thread")

    @cmake_preset
    def cmake_args(self):
        return [
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            self.define("IGNORE_ABSOLUTE_TRANSITIVE_DEPENDENCIES", True),
            self.define("libwda_DIR:PATH", self.spec["libwda"].prefix),
        ]

    @sanitize_paths
    def setup_run_environment(self, run_env):
        run_env.prepend_path("CET_PLUGIN_PATH", self.prefix.lib)
