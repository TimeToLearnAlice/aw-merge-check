if [ "$V" = test ]; then
  adb install -t apk/fix.apk; adb install -t apk/test.apk; T=net.activitywatch.android.debug.test
  adb shell pm list instrumentation
  R=$(adb shell pm list instrumentation | grep -o 'net.activitywatch[^ ]*' | head -1)
  for c in NetworkDeniedNoticeTest DashboardErrorPaintTest DashboardThemePaintTest; do adb shell am instrument -w -e class net.activitywatch.android.$c $R | tee -a out/log.txt | tail -25; done
else python3 probe.py; fi
