vcpkg_from_github(
    OUT_SOURCE_PATH SOURCE_PATH
    REPO paticcaa/pain
    REF cef62a9eaceadc041f8d2f8e72aa2f7913e04cec
    SHA512 20fb822860b8db5aa3190ba8af487860733135b57d10b1ceead4d808c72df79d2c2e73e6652021a221586c3ae9c7523cbd1374a266503c09b7927c07b5fe2ac3
)

# Use the SDK packaging rules from the same revision as the source.
include("${SOURCE_PATH}/ports/pain/portfile.cmake")
