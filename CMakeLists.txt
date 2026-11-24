cmake_minimum_required(VERSION 3.21)
set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_VISIBILITY_PRESET hidden)

project(AutoDeafenForLinux VERSION 0.1.0)

add_library(${PROJECT_NAME} SHARED
    src/main.cpp
    src/popups.cpp
    src/range_slider.cpp
    src/level_config.cpp
    src/auth.cpp
    src/discord_link.cpp
    src/discord_socket.cpp
    src/helper_link.cpp
    src/private_folder.cpp
)
target_link_libraries(${PROJECT_NAME} ws2_32 advapi32)

if (NOT DEFINED ENV{GEODE_SDK})
    message(FATAL_ERROR "Set GEODE_SDK to the Geode SDK that mod.json asks for")
endif()

file(TO_CMAKE_PATH "$ENV{GEODE_SDK}" GEODE_SDK_DIR)

# Keeps the builder's folder names out of the finished mod.
add_compile_options(
    -ffile-prefix-map=${CMAKE_SOURCE_DIR}=.
    -ffile-prefix-map=${CMAKE_BINARY_DIR}=build
    -ffile-prefix-map=${GEODE_SDK_DIR}=geode
)
target_link_options(${PROJECT_NAME} PRIVATE "LINKER:/PDBALTPATH:%_PDB%")
add_subdirectory(${GEODE_SDK_DIR} ${CMAKE_CURRENT_BINARY_DIR}/geode)
setup_geode_mod(${PROJECT_NAME})
