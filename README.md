# My Faith V1.1

- All 52 weeks of 2027 Come, Follow Me readings and the final three weeks of 2026 are bundled. The 2027 display uses short descriptive topic labels, not verbatim official titles; each link opens the corresponding official lesson.
- UK date-based selection; next Sunday determines the FSY issue. Local ward schedules may differ. Seminary suggestions are based on the weekly home study reading, not the local class pacing.
- The December 2026 and January 2027 FSY titles and both annual youth themes are bundled. Subsequent months use refreshed metadata when available; otherwise open the official monthly issue. Beyond the 2027 Come, Follow Me schedule, the app opens the current official curriculum index; new year schedules must be added separately.
- Personal data remains in the browser's existing `heimdall-my-faith-v1` local storage key. Back up before replacing or moving the site; a different URL origin will not carry over saved records.

## Publish / enable refresh

Upload the contents of this directory to your GitHub repository (including the hidden `.github` directory and `scripts`). Use the `main` branch as the default, select Settings → Pages → Build and deployment → Source → GitHub Actions, enable Actions if needed, then run **Refresh and publish My Faith** manually from the Actions tab. Repository policy must permit the workflow to write contents and deploy Pages. This workflow is configured to run daily and deploy the refreshed public metadata; GitHub schedules may be delayed or disabled in inactive public repositories. It uses no personal data. Check the workflow logs for successful source retrieval. No live request was possible in the build environment. On source failures, the script retains previous verified metadata. This is an unofficial project; no account integration.
