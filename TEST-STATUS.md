# v1.9.1 candidate test status

Four Node VM suites passed with synthetic fixtures. The new suite exercises the merge event after deleting four of five entries, then exports and re-exports the result. Both pages were checked against the reported mixed negation, instruction, and credential examples. Existing suites cover validation, selective export, and encryption round trips and tamper rejection.

The extracted review ZIP was rebuilt and its Node tests run. A missing dependency was tested separately and must fail before output is created.

Real browser testing remains unverified in the build environment. Chromium's executable is unavailable. Keyboard repeat suppression, focus, actual navigation, clipboard, print and mobile behavior require browser testing. No cross-provider restoration was tested. No production deployment was performed.

Release preparation restores the Year page appearance selector and GitHub link. These UI additions were source-checked only and were not part of Clod’s browser qualification.
