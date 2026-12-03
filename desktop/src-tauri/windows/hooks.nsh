!macro NSIS_HOOK_POSTINSTALL
  CreateShortCut "$DESKTOP\SRMA Course.lnk" "$INSTDIR\srma-course-desktop.exe"
!macroend

!macro NSIS_HOOK_PREUNINSTALL
  Delete "$DESKTOP\SRMA Course.lnk"
!macroend
