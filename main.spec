# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.building.splash import Splash
from PyInstaller.utils.hooks import collect_data_files, collect_submodules
import prophet 
import os
import xgboost
prophet_path = os.path.dirname(prophet.__file__)
xgboost_path = os.path.dirname(xgboost.__file__)
datas = [] 
datas+= [(os.path.join(prophet_path,"__version__.py"),"prophet")]
datas += [(os.path.join(xgboost_path, "lib", "xgboost.dll"),"xgboost/lib")]
datas += [(os.path.join(xgboost_path, "VERSION"), "xgboost")]
datas += collect_data_files("prophet")
datas += collect_data_files("justext")
datas += [(r"assets\final-icon.ico", "assets")]
datas += [(r"assets\final-icon.png", "assets")]
a = Analysis(
    ['main.py'],
    pathex=[
    r"C:\Users\davob\OneDrive\Desktop\C software solutions\Business forecast"],
    binaries=[],
    datas=datas,
    hiddenimports=[
    "prophet",
    "prophet.plot",
    "prophet.models",
    "cmdstanpy",
    "plotly",
    "plotly.express",
    "xgboost",
    "xgboost.core",
    "xgboost.tracker",
    "xgboost.libpath"],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)

splash = Splash(
    r"assets\Splash-forecast-ai.png",
    binaries=a.binaries,
    datas=a.datas,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="BusinessForecastAI",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    icon = r"assets\final-icon.ico",
    console=False,
    splash=splash,
    version = "version_info.txt",
    disable_windowed_traceback=False,
)