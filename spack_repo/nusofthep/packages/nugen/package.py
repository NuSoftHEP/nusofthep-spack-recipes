# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack import *
from spack.package import *
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.fnal_art.packages.fnal_github_package.package import *
from spack.util.prefix import Prefix


class Nugen(CMakePackage, FnalGithubPackage):
    """Generator interfaces to art for GENIE and GiBUU."""

    repo = "NuSoftHEP/nugen"
    git = "https://github.com/%s" % repo
    license("Apache-2.0")
    version_patterns = ["v1_19_06", "1.20.03"]

    version("1.25.01", sha256="4551ece73e9098f4887331102118a1502d22938b50e944b10d29571703d0ff20")
    version("1.25.00", sha256="46f46808ad0cc2a370324ee8c3b801e3368b664911b5f8cda58d787ef87531fe")
    version("1.24.02", sha256="0d60722c8925d1e47c8d5b5385dbf70ce19f5b858f3fce91d24aecb45c61d435")
    version("1.24.01", sha256="f3de2897310b47ab44425c64f86842465a3ae11044d8bb296bc3e662fcbd5fba")
    version("1.24.00", sha256="5d07ef4e88af916fd9437ac8c1a34bfbd41e3b557ac31d2900eb44bcb9b6e7bd")
    version("1.23.06", sha256="cb69ac2e0939978813dac5039a6c9700284c7d47542c2c9386628e3a74fad0c4")
    version("1.23.05", sha256="ea8843b5aa8636be1754e651e9a93ba7a6a777119fa0d07b246d359071261200")
    version("1.23.04", sha256="ee57271b881d13c753a7d9c5b0ac4be5c0624080bc54eddf93d2fe2e67c96f3a")
    version("1.23.03", sha256="58b26e73fe9f36603ed68c2578f0a7e5d1ffe201c14b5e65df917682dd6f59d3")
    version("1.23.02", sha256="8929a0072f4075e56fa847ba6ffeea8ab734bb2212893842d8412370ebafe3f9")
    version("1.23.01sbn04", sha256="a1106b81f0ce89aa7210fec6313d46a572d01429940b0c2ee4b8109c13c11d87")
    version("1.23.01sbn02", sha256="8502b8bf99773bacd401ae664f682b44ef94644a69cee3b355442f6a1033bd33")
    version("1.23.01sbn01", sha256="d6a856c5f475b862112896b8d0c1273ecbb9d7b8765e746a0cbbd15588dbf10b")
    version("1.23.01", sha256="87dfbb279669cd17da6d80c4cb839c78f996d885b2266c9bf98a47d67805865d")
    version("1.23.00", sha256="9063f7d514375778d75e4fa908907ef498b127baf0ee8b22b6c9a9ade9d97fd7")
    version("1.22.04", sha256="457dfbdbbe7728409b615dccffe336612d861857d373e0fe3f87f8eaf8267398")
    version("1.22.03", sha256="e15e366359cc0d7428f87527bd7bb52e1e2b1387489c29b9d41d7a1868dd73a8")
    version("1.22.02", sha256="3bdd95c0ec1e567ebe918bf445b407d425a9fdccf66a55e8d52f17f772197ae7")
    version("1.21.08", sha256="efef61ab4fa00f24e1a724a48f82a921f6241d787136c904e5d57a0163dd23c2")
    version("1.21.07", sha256="56efb421a03c78a6397b89c3e42b06750eb66911232fec58708260009ecd7be9")
    version("1.22.02", sha256="3bdd95c0ec1e567ebe918bf445b407d425a9fdccf66a55e8d52f17f772197ae7")
    version("1.21.02", sha256="11dfa220c53c7d6c7593a84e3e37f3af44964e3461c111667c40a341095a6e80")
    version("1.21.00", sha256="84fab7eabe96a408c5927d6d948021866a8fcc7a1b6e342bce6ea5aaad9570f4")
    version("1.20.07", sha256="d8de1e474189e8030f00f0b1c35dc11625d45e9cd902b048bf46b0956fc52f83")
    version("1.20.03", sha256="0866f147f56090c6eb5033007be38cdc696e60679294c2941612b647e1131f30")
    version("develop", branch="develop", get_full_repo=True)

    cxxstd_variant("17", "20", default="17")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    # Build-only dependencies.
    depends_on("cmake@3.19:", type="build")
    depends_on("cetmodules", type="build")
    depends_on("nufinder", type="build")

    # Build and link dependencies.
    depends_on("art")
    depends_on("art-root-io")
    depends_on("blas")
    depends_on("canvas")
    depends_on("cetlib")
    depends_on("cetlib-except")
    depends_on("clhep")
    depends_on("dk2nudata")
    depends_on("dk2nugenie")
    depends_on("fhicl-cpp")
    depends_on("genie")
    depends_on("gsl")
    depends_on("ifdh-art")
    depends_on("lhapdf")
    depends_on("libxml2")
    depends_on("log4cpp")
    depends_on("messagefacility")
    depends_on("nusimdata")
    depends_on("pythia6")
    depends_on("root+fftw")

    # Conditional dependencies.
    depends_on("canvas-root-io", when="@:1.20.06")
    depends_on("postgresql", when="@:1.19.06")

    @cmake_preset
    def cmake_args(self):
        return [
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            self.define("IGNORE_ABSOLUTE_TRANSITIVE_DEPENDENCIES", True),
            self.define("GENIE_INC", self.spec["genie"].prefix.include),
        ]

    @sanitize_paths
    def setup_run_environment(self, run_env):
        run_env.prepend_path("CET_PLUGIN_PATH", self.prefix.lib)
