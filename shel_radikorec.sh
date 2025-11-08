#!/bin/bash

search="radikorec2025"
replace="./radikorec2025"
rm -f *.m4a
rm -f radikorec2025*.sh
python3 radikorec.py
chmod 777 radikorec2025*.sh
ls radikorec2025*.sh >shel_radikorec_.sh
chmod 777 shel_radikorec_.sh
sed -i "s#${search}#${replace}#g" shel_radikorec_.sh
