# Sonic Runners Revival ESR

Fixes the instant crash on launch for Sonic Runners Revival on older devices
(tested on iPhone 5s, iOS 12.5.8).

## Symptom
The app closes immediately. The crash report says:

    DYLD, Library not loaded: /System/Library/Frameworks/MetalPerformanceShadersGraph.framework/...
    Reason: image not found

## Cause
The binary was built against a newer iOS SDK and hard-links a framework that
only exists on iOS 14+. This script marks that link as weak (optional), so
older iOS versions skip it.

## What you need
- A copy of the Revival IPA you obtained yourself (not included here)
- Python 3, `zip`/`unzip`
- A way to sign and install (Sideloader, AltServer, or AppSync Unified on a jailbroken device)

## Steps
1. `unzip Revival.ipa`
2. `python3 weaken_dylib.py Payload/revival.app/revival MetalPerformanceShadersGraph`
3. `zip -r -y Revival_patched.ipa Payload`
4. Sign and install as usual.

## Troubleshooting
Check the crash report for the next missing library name and rerun step 2 with it.
List all linked libraries with `llvm-otool -L Payload/revival.app/revival`.

## Disclaimer
Unofficial, non-commercial, and not affiliated with Sega, Sonic Team, or the Revival team.
This is intended for OLDER DEVICES on iOS 10-13.
