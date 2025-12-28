cmake_minimum_required(VERSION 3.12)
project(FibonacciExcel LANGUAGES NONE)

find_program(PYTHON python REQUIRED)
find_program(PIP pip REQUIRED)
find_program(PYINSTALLER pyinstaller REQUIRED)

set(SOURCE fibonacci_excel.py)
set(REQ_FILE requirements.txt)

add_custom_target(install_deps
    COMMAND ${PIP} install -r ${REQ_FILE}
    COMMENT "Установка зависимостей из requirements.txt"
)

add_custom_target(fibonacci_exe
    DEPENDS install_deps
    COMMAND ${PYINSTALLER} --onefile --console ${SOURCE}
    WORKING_DIRECTORY ${CMAKE_CURRENT_SOURCE_DIR}
    COMMENT "Сборка автономного fibonacci_excel.exe"
)

add_custom_target(clean_all
    COMMAND ${CMAKE_COMMAND} -E remove_directory build dist __pycache__
    COMMAND ${CMAKE_COMMAND} -E remove -f fibonacci_excel.spec
    COMMAND ${CMAKE_COMMAND} -E remove -f fibonacci_times.xlsx
    COMMENT "Очистка артефактов сборки"
)