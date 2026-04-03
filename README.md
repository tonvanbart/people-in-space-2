This repo contains Python scripts and a Github Actions workflow to build a webpage showing the humans who are currently in space.

Many thanks to Cormac Quaid and the maintainers of https://corquaid.github.io/international-space-station-APIs/JSON/people-in-space.json for
providing the data source.

The Github Actions workflow runs on a cron schedule every 24 hours to fetch the data and regenerate the webpage.
Most of this was created using Claude Code and the OpenSpec skill, see https://github.com/Fission-AI/OpenSpec. 
