#!/usr/bin/env python3
# test_output_isolation — Tests that test builds never write to the real output/
# Author: Pito Salas and Claude Code
# Version: 1
# Created: 2026-12-17
# Updated: 2026-12-17
# Open Source Under MIT license
from pathlib import Path

from build import WebsiteBuilder

REAL_OUTPUT = Path(__file__).resolve().parent.parent / "output"


def test_builder_writes_outside_the_real_output():
    """Regression test: tests used to leave fake meeting data in output/."""
    builder = WebsiteBuilder()
    for owner in (builder, builder.page_builder, builder.asset_manager):
        assert owner.dist_dir == builder.dist_dir
        assert owner.dist_dir.resolve() != REAL_OUTPUT


def test_each_builder_gets_its_own_output():
    assert WebsiteBuilder().dist_dir != WebsiteBuilder().dist_dir
