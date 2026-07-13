"""Append all page generator functions to gen_all.py"""
import os

OUT_FILE = 'd:/vscode_project/gen_all.py'

# Read gen_func_model from gen_pages1.py
src = open('d:/vscode_project/gen_pages1.py', encoding='utf-8').read()
func_model_start = src.find('\ndef gen_func_model()')
func_model_end = src.rfind("\n    print('done:")
func_model_end = src.find('\n', func_model_end + 1)
gen_func_model_code = src[func_model_start:func_model_end + 1]

with open(OUT_FILE, 'a', encoding='utf-8') as f:
    f.write(gen_func_model_code)

print('appended gen_func_model')
