vcpkg_from_github(
    OUT_SOURCE_PATH SOURCE_PATH
    REPO paticcaa/pain
    REF 811d204cadf065109b3d226c8867010df7d3dcaa
    SHA512 83e6f525a94731cb1f2a94e197e415dee2238ad343db69be123efa8776ccf1809bad4493cf074aeca6197e19704f06c78fc3f05073296dddae708b07726390c7
)

# Use the SDK packaging rules from the same revision as the source.
include("${SOURCE_PATH}/ports/pain/portfile.cmake")
