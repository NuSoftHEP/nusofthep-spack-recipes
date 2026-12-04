# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack import *
from spack.package import *
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.fnal_art.packages.fnal_github_package.package import *


class Nusimdata(CMakePackage, FnalGithubPackage):
    """Nusimdata"""

    repo = "NuSoftHEP/nusimdata"
    git = "https://github.com/%s" % repo
    license("Apache-2.0")
    version_patterns = ["v1_24_05", "1.27.02"]

    version("develop", branch="develop", get_full_repo=True)
    version("1.30.01", sha256="38581fc4c9d8d3759f5eb8ba501feb6380960f3883663d94bea51adf64c4c9da")
    version("1.30.00", sha256="a876fed06f9721ce4f82704890e07f221444427680cdc57640adf874e2e8eb78")
    version("1.29.04", sha256="2ad0d84fab7586ec44db508532b111bbc4f22d5995e06103d4b1fbb50364f91d")
    version("1.29.03", sha256="a5bf4070eeadeea943f37966c34efb82510fef2364fc04c5f762b46c33aa7fc3")
    version("1.29.02", sha256="b3f7c27ed4cf6a7433afcce0df6518a5645d1e37a873ebe866b67a3c958814e6")
    version("1.29.01", sha256="51918b92357d088b11b90594ffb02f5de53729d2725ed7e7953d6a0c1222dd4c")
    version("1.29.00", sha256="b3658bed171770fe28bb8da1f1805017a96205c985f4f9b99c45c65e0019e6c7")
    version("1.28.06", sha256="da5c30b230b37f546612429688e3b4195bdd7b49beccf1f5001ed49cab8717c5")
    version("1.28.05", sha256="edfc013a790e6f8633088931cd54b7a60adeb4197c87849c3cad124c3dfade9c")
    version("1.28.04", sha256="43b2e51708a295c7a8a4c4cf7ad4cb86741e1f086470b6ed15659ce4c5fb02e1")
    version("1.28.03", sha256="b81590e2822421fc3f9a8849e57107f90a3f254334da25b1db03140ec2a2701d")
    version("1.27.02", sha256="ed61e94ef931ed6383299db281c54df82136dfe5331492072ac1a3f08770b6a8")

    cxxstd_variant("17", "20", default="17")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    # Build and link dependencies.
    depends_on("cetmodules", type="build")

    depends_on("canvas")
    depends_on("canvas-root-io")
    depends_on("cetlib-except")
    depends_on("dk2nudata")
    depends_on("nufinder", when="@1.27.02:")
    depends_on("root")

    @cmake_preset
    def cmake_args(self):
        return [self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd")]
