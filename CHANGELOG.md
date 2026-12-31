# Changelog

All notable changes to this project will be documented in this file.

## [2.21.0](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.20.2...v2.21.0) (2026-12-29)

### Added

* accept device type 60 as a fan ([#133](https://github.com/SSmale/Duux-Home-Assistant/issues/133)) ([2b4fb63](https://github.com/SSmale/Duux-Home-Assistant/commit/2b4fb63684a8c17b7f3134aab36dc1f83b857a1e))
* add Whisper Flex Gen2 ([#133](https://github.com/SSmale/Duux-Home-Assistant/issues/133)) ([01a11fc](https://github.com/SSmale/Duux-Home-Assistant/commit/01a11fc5a1b8178b7188a18b55ffe3c155588247))
* add Whisper Flex Gen2 ([#133](https://github.com/SSmale/Duux-Home-Assistant/issues/133)) ([#177](https://github.com/SSmale/Duux-Home-Assistant/issues/177)) ([d0a5a10](https://github.com/SSmale/Duux-Home-Assistant/commit/d0a5a10493004e426609d864056bcc58543f07b3))

## [2.20.2](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.20.1...v2.20.2) (2026-12-25)

* check the Connected sensor changes between two polls ([3e93d8d](https://github.com/SSmale/Duux-Home-Assistant/commit/3e93d8d6c7cc3516fe5faae8b8c4459f7d5c85a1))
* drive PRs 172-174 end to end against the mock server ([1cdb670](https://github.com/SSmale/Duux-Home-Assistant/commit/1cdb6707f8d553842828e466e4d80d09b764e33a))
* end-to-end checks for the fan preset, Connected sensor and outage fixes ([#175](https://github.com/SSmale/Duux-Home-Assistant/issues/175)) ([eb376d0](https://github.com/SSmale/Duux-Home-Assistant/commit/eb376d04d28a9c1db59cf1fb4ca7219c32804987)), references [#172](https://github.com/SSmale/Duux-Home-Assistant/issues/172) [#173](https://github.com/SSmale/Duux-Home-Assistant/issues/173) [#174](https://github.com/SSmale/Duux-Home-Assistant/issues/174)
* let the mock flip connectivity so the e2e Connected sensor test sees a change ([057e49e](https://github.com/SSmale/Duux-Home-Assistant/commit/057e49e4392166d3c40d6c020e92c71f4f5f2a4b))
* open a PR when a pre-* branch is pushed ([367ca32](https://github.com/SSmale/Duux-Home-Assistant/commit/367ca32e842e697ce922983c8fdb286731a95208))
* open a PR when a pre-* branch is pushed ([#156](https://github.com/SSmale/Duux-Home-Assistant/issues/156)) ([c1b2963](https://github.com/SSmale/Duux-Home-Assistant/commit/c1b2963dcdfdea0f81c75c1a3ac078a7d4083333))
* open pre-branch PRs with the PR bot App token ([f06c178](https://github.com/SSmale/Duux-Home-Assistant/commit/f06c17830ac5f32c401c102e8c1bf8c06571e256))

### Fixed

* mark devices unavailable when Duux is unreachable ([ea8f864](https://github.com/SSmale/Duux-Home-Assistant/commit/ea8f864ad7e40d2b94932ec6ac41a39b1d78b211))
* send the correct command for fan presets ([654e98f](https://github.com/SSmale/Duux-Home-Assistant/commit/654e98f7e6fbf6e963c887621dcee9afcfd1bbd7))
* update the Connected sensor on every poll ([47d30da](https://github.com/SSmale/Duux-Home-Assistant/commit/47d30daa040331839c3130c7f884cd5f6defe8a0))

## [2.20.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.20.0...v2.20.1) (2026-12-23)

* put the Whisper Flex 2 preset note under Whisper Flex 2 ([679d9b9](https://github.com/SSmale/Duux-Home-Assistant/commit/679d9b9f5d9e7c542c098e0568f77deea0b72365))

### Fixed

* block preset changes on Whisper Flex 2 until they work ([#123](https://github.com/SSmale/Duux-Home-Assistant/issues/123)) ([e896936](https://github.com/SSmale/Duux-Home-Assistant/commit/e896936554eb2bdef8bce0fbf9dfaa71f838f363))
* block preset changes on Whisper Flex 2 until they work ([#171](https://github.com/SSmale/Duux-Home-Assistant/issues/171)) ([07fd8a1](https://github.com/SSmale/Duux-Home-Assistant/commit/07fd8a1e25cf699fc2fea38cbafea2b443dd3f31)), references [#123](https://github.com/SSmale/Duux-Home-Assistant/issues/123)

## [2.20.0](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.19.0...v2.20.0) (2026-12-23)

* adds a mock Duux server for local testing ([a9b4e8a](https://github.com/SSmale/Duux-Home-Assistant/commit/a9b4e8a5229909079ea417c7df48ab7780dec701))
* merge master into mock server branch ([a728421](https://github.com/SSmale/Duux-Home-Assistant/commit/a728421e56fe1d9638e5fa6f5d7a04801e94c666))

### Added

* add Edge heater 2000 mock device and harden the mock server ([b1b8adb](https://github.com/SSmale/Duux-Home-Assistant/commit/b1b8adbb62fc682060b37bb061081d27a2944a6b))
* mock Duux server for testing without a device ([c986284](https://github.com/SSmale/Duux-Home-Assistant/commit/c986284544df01df53d7381ad257c64d9821af77))

## [2.19.0](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.18.0...v2.19.0) (2026-12-23)

* add manual mutation testing with mutmut ([#170](https://github.com/SSmale/Duux-Home-Assistant/issues/170)) ([375ed98](https://github.com/SSmale/Duux-Home-Assistant/commit/375ed98c67ca9f8e7f20cf2d59af8a8eae3122bd)), references [#113](https://github.com/SSmale/Duux-Home-Assistant/issues/113)
* add mutation testing with mutmut and tests for surviving mutants ([38d0651](https://github.com/SSmale/Duux-Home-Assistant/commit/38d0651f2ffa1cf81b911e5a5f99371bd4c6703b))
* add ruff, pre-commit and a lint CI job ([a65ed35](https://github.com/SSmale/Duux-Home-Assistant/commit/a65ed35ac463956b7edbd3c447269530793e1c65))
* add ruff, pre-commit and a lint CI job ([#169](https://github.com/SSmale/Duux-Home-Assistant/issues/169)) ([38ad18c](https://github.com/SSmale/Duux-Home-Assistant/commit/38ad18c0a52c98bdc4c4eb38c210d7dd66ba854b)), references [#118](https://github.com/SSmale/Duux-Home-Assistant/issues/118)
* add weekly and on-demand mutation test workflow ([e60b51c](https://github.com/SSmale/Duux-Home-Assistant/commit/e60b51cb293137f263ddc372f73d9be09a9cdfa7))
* adds ruff and config ([b4336b5](https://github.com/SSmale/Duux-Home-Assistant/commit/b4336b587e13a0ef6a405e7544b1bacd417a7807))
* aligns versions ([7fac36c](https://github.com/SSmale/Duux-Home-Assistant/commit/7fac36ce8118d712195087fbb94b210c55cf8e36))
* fix ([57778f4](https://github.com/SSmale/Duux-Home-Assistant/commit/57778f47af8d904f6f5cbe00d6ac0a6bc3659eda))
* fix ([b626ed2](https://github.com/SSmale/Duux-Home-Assistant/commit/b626ed2b4b6053127a221c67b24f8b94a4663024))
* fix mutation testing CI wording in README ([5645169](https://github.com/SSmale/Duux-Home-Assistant/commit/56451696784ca4d3840ad7820532eb4faea6892a))
* getting the config flow to auto reload the integration ([dada8d7](https://github.com/SSmale/Duux-Home-Assistant/commit/dada8d724aaed812279544520e1c328ebdd3531f))
* merge master and fix ruff findings ([a8afe18](https://github.com/SSmale/Duux-Home-Assistant/commit/a8afe185d45a360861f8d18505d3841c202246b6))
* merge master into feat/config-flows ([a3ed0ee](https://github.com/SSmale/Duux-Home-Assistant/commit/a3ed0ee8ab792d6477a40ab40ec6669388854fc6))
* merge master into feat/config-flows ([22bcaf7](https://github.com/SSmale/Duux-Home-Assistant/commit/22bcaf7277579fda96dc4bfe5f2b3a22671c8b4c))
* merge master into pre-118 ([7a79ab7](https://github.com/SSmale/Duux-Home-Assistant/commit/7a79ab7ac3fee6a89ddbbfdff320ac4203913ba6))

### Added

* adds the ability for the use to set the order of the mapping ([#92](https://github.com/SSmale/Duux-Home-Assistant/issues/92)) ([30cb20a](https://github.com/SSmale/Duux-Home-Assistant/commit/30cb20a3f4197aa88f2630cb9a93f572cef9515d)), closes [#28](https://github.com/SSmale/Duux-Home-Assistant/issues/28)
* adds the parts to allow the flow to work ([645b34a](https://github.com/SSmale/Duux-Home-Assistant/commit/645b34aa32aae3676fe40c4e42ed8453ac63b2cb))
* initial work to allow the user to pick their own config for the heat level ([def9124](https://github.com/SSmale/Duux-Home-Assistant/commit/def9124ae253fe9aa05a34c62a68d7b05724d458))
* let users map each Edge heater's heat levels to presets ([9709e88](https://github.com/SSmale/Duux-Home-Assistant/commit/9709e8803a8785fe059e7f264519509e6977ef5f)), references [#92](https://github.com/SSmale/Duux-Home-Assistant/issues/92)

### Fixed

* key diagnostics mode mappings by position, not device id ([d31cfbd](https://github.com/SSmale/Duux-Home-Assistant/commit/d31cfbd9a8786b778d7f9021e3c00bb1e9f44738))
* merge issues ([ece6f3b](https://github.com/SSmale/Duux-Home-Assistant/commit/ece6f3beb63338bae6ffa4b14d21fdb5725bc90a))
* removes invalid key in manifest ([4b045f4](https://github.com/SSmale/Duux-Home-Assistant/commit/4b045f4c93301bbfa45762409d646988d6818cab))

## [2.18.0](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.17.8...v2.18.0) (2026-12-22)

### Added

* swing and tilt switches for the Whisper Flex ([02e08b8](https://github.com/SSmale/Duux-Home-Assistant/commit/02e08b8d606cb6e8bb7c1ccff797ce433c678faa)), references [#125](https://github.com/SSmale/Duux-Home-Assistant/issues/125)
* swing and tilt switches for the Whisper Flex ([#168](https://github.com/SSmale/Duux-Home-Assistant/issues/168)) ([4103cdc](https://github.com/SSmale/Duux-Home-Assistant/commit/4103cdc4ebee2766136be97144751f794c4be852)), references [#125](https://github.com/SSmale/Duux-Home-Assistant/issues/125)

## [2.17.8](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.17.7...v2.17.8) (2026-12-22)

* label issues from templates and add a PR template ([1bf8924](https://github.com/SSmale/Duux-Home-Assistant/commit/1bf8924319e814e969bb97298be86b3b30137623))
* label issues from templates and add a PR template ([#167](https://github.com/SSmale/Duux-Home-Assistant/issues/167)) ([e2d0d58](https://github.com/SSmale/Duux-Home-Assistant/commit/e2d0d580dd93e0a893614530325bc428e0798893))
* **release:** 2.17.2-pre-140.1 [skip ci] ([131fabc](https://github.com/SSmale/Duux-Home-Assistant/commit/131fabcd02c8a3e97cb235815d7fff9455748542))
* removes request requirement ([9db164d](https://github.com/SSmale/Duux-Home-Assistant/commit/9db164db274817378b4cca3407091f5720861b17))

### Fixed

* set min_temp to 5 for Duux Threesixty 2023 ([#140](https://github.com/SSmale/Duux-Home-Assistant/issues/140)) ([202ee77](https://github.com/SSmale/Duux-Home-Assistant/commit/202ee7717d4a3f1f5837b3fffa00873455c3381d))

## [2.17.7](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.17.6...v2.17.7) (2026-12-22)

* regenerate README device list for original Bora ([a028c47](https://github.com/SSmale/Duux-Home-Assistant/commit/a028c47dcf78bb401d161888e5937866e12c7c67))

### Fixed

* only expose child lock switch on original Bora ([57817d3](https://github.com/SSmale/Duux-Home-Assistant/commit/57817d3d82896f5ac26c0423976946283693f365))
* only expose child lock switch on original Bora ([#163](https://github.com/SSmale/Duux-Home-Assistant/issues/163)) ([2e3352b](https://github.com/SSmale/Duux-Home-Assistant/commit/2e3352b0d45941725565bf49f3cb2d7d7c1abe7b)), closes [#162](https://github.com/SSmale/Duux-Home-Assistant/issues/162), references [#162](https://github.com/SSmale/Duux-Home-Assistant/issues/162)
* restore cleaning mode switch on original Bora ([69da856](https://github.com/SSmale/Duux-Home-Assistant/commit/69da85694b23f4c880bab99c6bb12bf814a64e6f))
* restore cleaning mode switch on original Bora ([#166](https://github.com/SSmale/Duux-Home-Assistant/issues/166)) ([8ecfdfc](https://github.com/SSmale/Duux-Home-Assistant/commit/8ecfdfc29e2b4b37ca7b452b34649e958671a6cf)), references [#163](https://github.com/SSmale/Duux-Home-Assistant/issues/163)

## [2.17.6](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.17.5...v2.17.6) (2026-12-21)

* cover device list script and unrecognised-device load path ([f6d4095](https://github.com/SSmale/Duux-Home-Assistant/commit/f6d409512e00ab5ccec670845da5e4bebb313bde))
* drop unused info.md and generate README device list ([cd2d13d](https://github.com/SSmale/Duux-Home-Assistant/commit/cd2d13d39d005ef9c943d8cd39495cbd61899c7e))
* drop unused info.md and generate README device list ([#165](https://github.com/SSmale/Duux-Home-Assistant/issues/165)) ([0f6fb71](https://github.com/SSmale/Duux-Home-Assistant/commit/0f6fb71dd060ecdb449a094ebf9f093320d146fb)), references [#164](https://github.com/SSmale/Duux-Home-Assistant/issues/164)
* exclude script entry point from coverage ([a17a7fb](https://github.com/SSmale/Duux-Home-Assistant/commit/a17a7fbc159c4d114ecd3cc32ab7150b24062b70))
* fix device list test input ([9b34d51](https://github.com/SSmale/Duux-Home-Assistant/commit/9b34d517f81a63cf0b19f25c7588027c1de7ab85))
* keep device-not-supported issue template in sync with repair link ([3497ade](https://github.com/SSmale/Duux-Home-Assistant/commit/3497aded111ad8e22dd413d9b2d8a8a7621835ff))
* keep device-not-supported issue template in sync with repair link ([#164](https://github.com/SSmale/Duux-Home-Assistant/issues/164)) ([215eb6c](https://github.com/SSmale/Duux-Home-Assistant/commit/215eb6c323972d910f0e374400c2ca9105221cb9))

### Fixed

* require Home Assistant 2026.11 for native climate temperature ([e5b3bad](https://github.com/SSmale/Duux-Home-Assistant/commit/e5b3badd0db8e7136d0b54563eadaba829225172))
* require Home Assistant 2026.11 for native climate temperature ([#161](https://github.com/SSmale/Duux-Home-Assistant/issues/161)) ([d1f1201](https://github.com/SSmale/Duux-Home-Assistant/commit/d1f1201d26627287c821c2ca2b1197ebf169d758))

## [2.17.5](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.17.4...v2.17.5) (2026-12-19)

### Fixed

* use native temperature properties in climate entity ([#160](https://github.com/SSmale/Duux-Home-Assistant/issues/160)) ([0b20fbc](https://github.com/SSmale/Duux-Home-Assistant/commit/0b20fbc1659023c051be70f8a8547078ca48d4e6)), closes [#159](https://github.com/SSmale/Duux-Home-Assistant/issues/159)
* use native temperature properties on climate entities ([022de80](https://github.com/SSmale/Duux-Home-Assistant/commit/022de80b133f241433f2526b6fe929d936de2b56))

## [2.17.4](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.17.3...v2.17.4) (2026-12-18)

* add CLAUDE.md ([#148](https://github.com/SSmale/Duux-Home-Assistant/issues/148)) ([f4a9060](https://github.com/SSmale/Duux-Home-Assistant/commit/f4a9060a2bfc0df65ccde469c9efebb157f7df8b))
* push release commit with deploy key ([#152](https://github.com/SSmale/Duux-Home-Assistant/issues/152)) ([fd83ed8](https://github.com/SSmale/Duux-Home-Assistant/commit/fd83ed87d91385382a0be2d5978a2b92b1f2abaa))
* stop committing release files on prerelease branches ([#151](https://github.com/SSmale/Duux-Home-Assistant/issues/151)) ([557a253](https://github.com/SSmale/Duux-Home-Assistant/commit/557a25330fbd1b44296ecdd642f04652b0ecb5e9))
* use commitlint.config.mjs and ignore promoted fork commits ([#154](https://github.com/SSmale/Duux-Home-Assistant/issues/154)) ([61a9348](https://github.com/SSmale/Duux-Home-Assistant/commit/61a9348df6450590d556cb6b75376988a3ec46b0))

### Fixed

* avoid ZeroDivisionError for fans without speeds and invalid connection type ([6b2758a](https://github.com/SSmale/Duux-Home-Assistant/commit/6b2758a29ea7d411a849ebcf86987b679c24fb1e))
* avoid ZeroDivisionError for fans without speeds and invalid connection type ([#157](https://github.com/SSmale/Duux-Home-Assistant/issues/157)) ([60cf885](https://github.com/SSmale/Duux-Home-Assistant/commit/60cf88540d0afc5090189871131de41259fd7c5c)), closes [#143](https://github.com/SSmale/Duux-Home-Assistant/issues/143)

## [2.17.3](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.17.2...v2.17.3) (2026-12-10)

* add ADR on keeping on release commits ([#147](https://github.com/SSmale/Duux-Home-Assistant/issues/147)) ([1352324](https://github.com/SSmale/Duux-Home-Assistant/commit/13523241e01a8b3ea63f17328833c13a6ac49377))
* only ignore commits tagged [skip ci] or [ci skip] in commitlint ([#145](https://github.com/SSmale/Duux-Home-Assistant/issues/145)) ([7d3e0b2](https://github.com/SSmale/Duux-Home-Assistant/commit/7d3e0b27c8f6a45d6bcad239a0800390f25518ec))

### Fixed

* fixes the neo type ([#127](https://github.com/SSmale/Duux-Home-Assistant/issues/127)) ([2a663ac](https://github.com/SSmale/Duux-Home-Assistant/commit/2a663acc1eb397b6f6763bad575aae340857f668)), references [#126](https://github.com/SSmale/Duux-Home-Assistant/issues/126)

## [2.17.3-pre-126.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.17.2...v2.17.3-pre-126.1) (2026-12-08)

* merge master into pre-126 ([47a6cf7](https://github.com/SSmale/Duux-Home-Assistant/commit/47a6cf7b6b98e651eaae4a42730d0ba1e2a25613))
* only ignore commits tagged [skip ci] or [ci skip] in commitlint ([#145](https://github.com/SSmale/Duux-Home-Assistant/issues/145)) ([7d3e0b2](https://github.com/SSmale/Duux-Home-Assistant/commit/7d3e0b27c8f6a45d6bcad239a0800390f25518ec))
* **release:** 2.17.2-pre-126.1 [skip ci] ([9321ea7](https://github.com/SSmale/Duux-Home-Assistant/commit/9321ea76c24a8bec2224a789e6ef34ec2f271c5e))

### Fixed

* correctly classify Duux Neo as humidifier instead of air purifier ([#126](https://github.com/SSmale/Duux-Home-Assistant/issues/126)) ([fd83547](https://github.com/SSmale/Duux-Home-Assistant/commit/fd83547b79e9d104a94a5695b5666d2294cc7e29))

## [2.17.2](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.17.1...v2.17.2) (2026-12-08)

### Fixed

* remove requests requirement so hassfest validation passes ([#144](https://github.com/SSmale/Duux-Home-Assistant/issues/144)) ([cf1a337](https://github.com/SSmale/Duux-Home-Assistant/commit/cf1a33763d99c915565ac3682c7ff0daa5bd4a10))

## [2.17.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.17.0...v2.17.1) (2026-06-27)

## [2.17.1-pre-121.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.17.0...v2.17.1-pre-121.1) (2026-06-26)

### Fixed

* use set_horosc_angle() instead of non-existent set_horosc() ([168f5a8](https://github.com/SSmale/Duux-Home-Assistant/commit/168f5a85ebcff55fa10528ac14fad737cfbdad2f))

## [2.17.0](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.16.1...v2.17.0) (2026-06-25)

### Added

* adds support for Duux North AC ([#116](https://github.com/SSmale/Duux-Home-Assistant/issues/116)) ([94789f0](https://github.com/SSmale/Duux-Home-Assistant/commit/94789f02328a9c04f425c1f9c34fcb979a167023)), closes [#115](https://github.com/SSmale/Duux-Home-Assistant/issues/115)

## [2.17.0-pre-115.2](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.17.0-pre-115.1...v2.17.0-pre-115.2) (2026-06-24)

### Fixed

* prevent UnboundLocalError in async_set_preset_mode ([#110](https://github.com/SSmale/Duux-Home-Assistant/issues/110)) ([#114](https://github.com/SSmale/Duux-Home-Assistant/issues/114)) ([67d451f](https://github.com/SSmale/Duux-Home-Assistant/commit/67d451f7013c78374445c53ec4174e4dcbcd24ef))

## [2.16.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.16.0...v2.16.1) (2026-06-24)

### Fixed

* prevent UnboundLocalError in async_set_preset_mode ([#110](https://github.com/SSmale/Duux-Home-Assistant/issues/110)) ([#114](https://github.com/SSmale/Duux-Home-Assistant/issues/114)) ([67d451f](https://github.com/SSmale/Duux-Home-Assistant/commit/67d451f7013c78374445c53ec4174e4dcbcd24ef))

## [2.16.1-pre-110.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.16.0...v2.16.1-pre-110.1) (2026-06-24)

### Fixed

* prevent UnboundLocalError in async_set_preset_mode ([#110](https://github.com/SSmale/Duux-Home-Assistant/issues/110)) ([acf6dd8](https://github.com/SSmale/Duux-Home-Assistant/commit/acf6dd874b695cd7c176a02f3d2a75ed81b780d4))

## [2.16.0](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.15.0...v2.16.0) (2026-06-22)

### Added

* adds in the custom block for the elevate fan ([7127f4e](https://github.com/SSmale/Duux-Home-Assistant/commit/7127f4eb403d5d6d917aee8098606d0b885f60a3))
* adds the ionzer switch ([e890db2](https://github.com/SSmale/Duux-Home-Assistant/commit/e890db2b2bd1f76d97b0c07c00a36162c054b3e1))

## [2.15.0](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.14.3...v2.15.0) (2026-06-20)

### Added

* adds tests for the project ([#109](https://github.com/SSmale/Duux-Home-Assistant/issues/109)) ([53d0968](https://github.com/SSmale/Duux-Home-Assistant/commit/53d0968070a1f061b9dab0756325a4fee5561584))

## [2.15.0-pre-109.2](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.15.0-pre-109.1...v2.15.0-pre-109.2) (2026-06-20)

### Fixed

* fixes code issues with select ([280bf29](https://github.com/SSmale/Duux-Home-Assistant/commit/280bf29f58a73ce205e85261f2680bbd658b9273))

## [2.15.0-pre-109.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.14.3...v2.15.0-pre-109.1) (2026-06-20)

### Added

* adds tests for the project ([a35fff8](https://github.com/SSmale/Duux-Home-Assistant/commit/a35fff851cff4bf7f46a89394db20fefbe137e20))

## [2.14.3](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.14.2...v2.14.3) (2026-06-20)

### Fixed

* correct default value handling in current_option ([#102](https://github.com/SSmale/Duux-Home-Assistant/issues/102)) ([#108](https://github.com/SSmale/Duux-Home-Assistant/issues/108)) ([f3deaff](https://github.com/SSmale/Duux-Home-Assistant/commit/f3deaff9656b1e13cecf32495757a75a9945f099))

## [2.14.3-pre-102.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.14.2...v2.14.3-pre-102.1) (2026-06-20)

### Fixed

* correct default value handling in current_option ([#102](https://github.com/SSmale/Duux-Home-Assistant/issues/102)) ([8225faa](https://github.com/SSmale/Duux-Home-Assistant/commit/8225faa0828cea5a7566d969b76d1304723bccec))

## [2.14.2](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.14.1...v2.14.2) (2026-06-20)

### Fixed

* adds in swing and tilt for ultimate fan ([#95](https://github.com/SSmale/Duux-Home-Assistant/issues/95)) ([8a6d288](https://github.com/SSmale/Duux-Home-Assistant/commit/8a6d2883f1f9b5f76b647e0ec7bb13e5b7267975))

## [2.14.2-pre-95.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.14.1...v2.14.2-pre-95.1) (2026-06-20)

### Fixed

* adds in swing and tilt for ultimate fan ([d7c7e91](https://github.com/SSmale/Duux-Home-Assistant/commit/d7c7e91b8376390270ec440a6df0da86874bb3da))
* fixes variable type for power controls ([52fb0ed](https://github.com/SSmale/Duux-Home-Assistant/commit/52fb0ed7031bf5bcab4edde7bdb22cfea5796b54))

## [2.14.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.14.0...v2.14.1) (2026-06-20)

### Fixed

* fixes the flashing of the cards ([#84](https://github.com/SSmale/Duux-Home-Assistant/issues/84)) ([#103](https://github.com/SSmale/Duux-Home-Assistant/issues/103)) ([4461577](https://github.com/SSmale/Duux-Home-Assistant/commit/446157781287dd70b6efe3a6265eda1c84722747))

## [2.14.1-beta.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.14.0...v2.14.1-beta.1) (2026-06-20)

### Fixed

* fixes the flashing of the cards ([#84](https://github.com/SSmale/Duux-Home-Assistant/issues/84)) ([df9c3bd](https://github.com/SSmale/Duux-Home-Assistant/commit/df9c3bde4739daa95c7657988b1c79ef3eedc03f))

## [2.14.0](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.13.2...v2.14.0) (2026-06-19)

### Added

* allows users to delete devices ([#85](https://github.com/SSmale/Duux-Home-Assistant/issues/85)) ([9503930](https://github.com/SSmale/Duux-Home-Assistant/commit/9503930ff4390ae4865b69a1a26321fa1b2f15c1))

## [2.13.2](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.13.1...v2.13.2) (2026-06-19)

### Fixed

* rename min/max params in set_speed to avoid shadowing builtins ([#101](https://github.com/SSmale/Duux-Home-Assistant/issues/101)) ([a39bea8](https://github.com/SSmale/Duux-Home-Assistant/commit/a39bea8592a25a976fc6bc8fb47f14d538c04e1c)), closes [#100](https://github.com/SSmale/Duux-Home-Assistant/issues/100)

## [2.13.2-pre-100.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.13.1...v2.13.2-pre-100.1) (2026-06-19)

### Fixed

* rename min/max params in set_speed to avoid shadowing builtins ([#100](https://github.com/SSmale/Duux-Home-Assistant/issues/100)) ([a2b7db8](https://github.com/SSmale/Duux-Home-Assistant/commit/a2b7db812dac14e9a669f17b2289c07a56b01cc6))

## [2.13.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.13.0...v2.13.1) (2026-06-19)

### Fixed

* handle null googleDeviceType during device discovery ([#96](https://github.com/SSmale/Duux-Home-Assistant/issues/96)) ([#99](https://github.com/SSmale/Duux-Home-Assistant/issues/99)) ([f77b0bc](https://github.com/SSmale/Duux-Home-Assistant/commit/f77b0bc9e01424aebde3c22acce2e001fce894ac))

## [2.13.1-pre-96.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.13.0...v2.13.1-pre-96.1) (2026-06-19)

### Fixed

* handle null googleDeviceType during device discovery ([#96](https://github.com/SSmale/Duux-Home-Assistant/issues/96)) ([537cef3](https://github.com/SSmale/Duux-Home-Assistant/commit/537cef3ac9d2796fcc01bbf3f27918eac8757060))

## [2.13.0](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.12.0...v2.13.0) (2026-06-19)

### Added

* add Greek translations ([#97](https://github.com/SSmale/Duux-Home-Assistant/issues/97)) ([#98](https://github.com/SSmale/Duux-Home-Assistant/issues/98)) ([f3fce19](https://github.com/SSmale/Duux-Home-Assistant/commit/f3fce198f8719f605d09c99edd24aaf1566006d2))

## [2.13.0-pre-97.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.12.0...v2.13.0-pre-97.1) (2026-06-19)

### Added

* add Greek translations ([#97](https://github.com/SSmale/Duux-Home-Assistant/issues/97)) ([ea07503](https://github.com/SSmale/Duux-Home-Assistant/commit/ea07503904600c02c65f839b62f691f65850d72f))

## [2.12.0](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.11.2...v2.12.0) (2026-06-19)

### Added

* adds swing for fans, connection type and translations ([#82](https://github.com/SSmale/Duux-Home-Assistant/issues/82)) ([4f248a2](https://github.com/SSmale/Duux-Home-Assistant/commit/4f248a2706577f743a3f92860fbdfc2125b9f47e))

## [2.12.0-pre-81.2](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.12.0-pre-81.1...v2.12.0-pre-81.2) (2026-06-19)

### Fixed

* fixes translations ([7e20acc](https://github.com/SSmale/Duux-Home-Assistant/commit/7e20accb9391d0ac86d5bbb7713f9cec49b6e9fb))

## [2.12.0-pre-81.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.11.2...v2.12.0-pre-81.1) (2026-06-17)

### Added

* adds connection type sensor ([2d70138](https://github.com/SSmale/Duux-Home-Assistant/commit/2d701380ad2bc6eec23085ef0a9380a87e291d35))
* adds swing to the integration ([ec47b85](https://github.com/SSmale/Duux-Home-Assistant/commit/ec47b851c1f79c1cea83a8a414213bbfa28aff72))
* adds translations for the select and a warning if the mode is set wrong ([f567051](https://github.com/SSmale/Duux-Home-Assistant/commit/f567051d38e37e257d5cec916e2c2a4314bde9ea))

## [2.11.2](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.11.1...v2.11.2) (2026-06-16)

### Fixed

* restore translated states for TVOC and AQ sensors; add missing translations (DE/IT + new entities) ([#80](https://github.com/SSmale/Duux-Home-Assistant/issues/80)) ([3ba9cba](https://github.com/SSmale/Duux-Home-Assistant/commit/3ba9cbacd3b7a1f2956582a374f6dd04e087c329))

## [2.11.2-pre-79.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.11.1...v2.11.2-pre-79.1) (2026-06-15)

### Fixed

* restore translated states for TVOC and AQ sensors; add missing translations (DE/IT + new entities) ([#79](https://github.com/SSmale/Duux-Home-Assistant/issues/79)) ([bce8ca3](https://github.com/SSmale/Duux-Home-Assistant/commit/bce8ca30131d20b6dba7020a80eec0b267595d78))

## [2.11.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.11.0...v2.11.1) (2026-06-12)

### Fixed

* fixes the fan speed settings and updates the docs ([8eae757](https://github.com/SSmale/Duux-Home-Assistant/commit/8eae7576e313bb5c9f7d509c3d978582e9325757))

## [2.12.0-pre-68.3](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.12.0-pre-68.2...v2.12.0-pre-68.3) (2026-06-12)

### Fixed

* puts MR removed code back ([99c67fe](https://github.com/SSmale/Duux-Home-Assistant/commit/99c67fe26d147bf62945f12755b840a1db4d60a2))

## [2.12.0-pre-68.2](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.12.0-pre-68.1...v2.12.0-pre-68.2) (2026-06-12)

### Fixed

* fixes the select funcs ([59f3d3f](https://github.com/SSmale/Duux-Home-Assistant/commit/59f3d3f9bcb6a4477f60603daca4a47317cf106b))

## [2.12.0-pre-68.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.11.0...v2.12.0-pre-68.1) (2026-06-12)

### Added

* adds flex ultimate ([70dc23b](https://github.com/SSmale/Duux-Home-Assistant/commit/70dc23b3979824c43f9868ad582f24f9f311ba36))
* adds initial support for elevate ([#70](https://github.com/SSmale/Duux-Home-Assistant/issues/70)) ([cc97983](https://github.com/SSmale/Duux-Home-Assistant/commit/cc979835eebf32e34f39d283d88182a79423e6cf))
* adds ossolation for fans ([8b5dc49](https://github.com/SSmale/Duux-Home-Assistant/commit/8b5dc49340123a03ca0c2c025ca87005e2bd9a57))
* adds support for the whisper fans ([8e7bcb2](https://github.com/SSmale/Duux-Home-Assistant/commit/8e7bcb29a565d62e5de496325c4384d2dd2a75b6))
* gets the ultimate fan setup ([0715f28](https://github.com/SSmale/Duux-Home-Assistant/commit/0715f28b7ff859ca1e68348a746290378f9dfa46))

### Fixed

* adds explicit features for the fan settings ([fb4c03b](https://github.com/SSmale/Duux-Home-Assistant/commit/fb4c03b733c137176f7671f82437723b94bee646))
* adds explicit features for the fan settings ([#69](https://github.com/SSmale/Duux-Home-Assistant/issues/69)) ([639c28c](https://github.com/SSmale/Duux-Home-Assistant/commit/639c28c335aaa25e159b9fe71acf32a63a618848))
* fixes merge issue ([8e777c2](https://github.com/SSmale/Duux-Home-Assistant/commit/8e777c23decd1d0381b834f210e308e1f9306b78))

## [2.11.0](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.10.0...v2.11.0) (2026-06-12)

### Added

* Add Duux Neo Humidifier support ([#55](https://github.com/SSmale/Duux-Home-Assistant/issues/55)) ([#58](https://github.com/SSmale/Duux-Home-Assistant/issues/58)) ([9562173](https://github.com/SSmale/Duux-Home-Assistant/commit/95621732a4505c65aa42493ebc073f05d59044ce))
* adds the Whisper Fans ([#51](https://github.com/SSmale/Duux-Home-Assistant/issues/51)) ([78395c8](https://github.com/SSmale/Duux-Home-Assistant/commit/78395c8ec493975446fd8111403ed26e7d1eb885)), closes [#69](https://github.com/SSmale/Duux-Home-Assistant/issues/69) [#70](https://github.com/SSmale/Duux-Home-Assistant/issues/70)

## [2.11.0-pre-55.3](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.11.0-pre-55.2...v2.11.0-pre-55.3) (2026-06-12)

### Fixed

* fixes merge issue with import ([3e5d4e7](https://github.com/SSmale/Duux-Home-Assistant/commit/3e5d4e78c9e1754574e080adbf07b90962ff9190))

## [2.11.0-pre-55.2](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.11.0-pre-55.1...v2.11.0-pre-55.2) (2026-06-12)

### Fixed

* fixes manifest ([5cb9644](https://github.com/SSmale/Duux-Home-Assistant/commit/5cb9644f925015539a31d7465094248bb6a2ff3f))

## [2.11.0-pre-55.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.10.0...v2.11.0-pre-55.1) (2026-06-12)

### Added

* Add Duux Neo Humidifier support ([#55](https://github.com/SSmale/Duux-Home-Assistant/issues/55)) ([e65fd09](https://github.com/SSmale/Duux-Home-Assistant/commit/e65fd09b6237bca331c103080906423f6292c6b0))
* adds neo support ([332769f](https://github.com/SSmale/Duux-Home-Assistant/commit/332769fa003072808539898b4542bc582f7901f3))
* adds the Whisper Fans ([#51](https://github.com/SSmale/Duux-Home-Assistant/issues/51)) ([78395c8](https://github.com/SSmale/Duux-Home-Assistant/commit/78395c8ec493975446fd8111403ed26e7d1eb885)), closes [#69](https://github.com/SSmale/Duux-Home-Assistant/issues/69) [#70](https://github.com/SSmale/Duux-Home-Assistant/issues/70)

## [2.11.0-pre-50.2](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.11.0-pre-50.1...v2.11.0-pre-50.2) (2026-06-12)

### Fixed

* reverts merge overrite ([23c9836](https://github.com/SSmale/Duux-Home-Assistant/commit/23c9836555dcfb0976f46441fbef0ff51c626412))

## [2.11.0-pre-50.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.10.0...v2.11.0-pre-50.1) (2026-06-12)

### Added

* adds initial support for elevate ([#70](https://github.com/SSmale/Duux-Home-Assistant/issues/70)) ([cc97983](https://github.com/SSmale/Duux-Home-Assistant/commit/cc979835eebf32e34f39d283d88182a79423e6cf))
* adds ossolation for fans ([8b5dc49](https://github.com/SSmale/Duux-Home-Assistant/commit/8b5dc49340123a03ca0c2c025ca87005e2bd9a57))
* adds support for the whisper fans ([8e7bcb2](https://github.com/SSmale/Duux-Home-Assistant/commit/8e7bcb29a565d62e5de496325c4384d2dd2a75b6))

### Fixed

* adds explicit features for the fan settings ([#69](https://github.com/SSmale/Duux-Home-Assistant/issues/69)) ([639c28c](https://github.com/SSmale/Duux-Home-Assistant/commit/639c28c335aaa25e159b9fe71acf32a63a618848))
* fixes merge issue ([8e777c2](https://github.com/SSmale/Duux-Home-Assistant/commit/8e777c23decd1d0381b834f210e308e1f9306b78))
* merge issues ([fa31b83](https://github.com/SSmale/Duux-Home-Assistant/commit/fa31b83f5452e344606ca0e7af613309db0418bd))

## [2.10.0](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.9.0...v2.10.0) (2026-06-12)

### Added

* adds support for the beam mini ([#37](https://github.com/SSmale/Duux-Home-Assistant/issues/37)) ([1dcaa20](https://github.com/SSmale/Duux-Home-Assistant/commit/1dcaa2029daeb41b12ec813e0ca8c0fcaa38c305))
* release trigger ([9e6718e](https://github.com/SSmale/Duux-Home-Assistant/commit/9e6718e4d905986011cb85721cabcdf5033a3e69))

### Fixed

* **climate, humidifier:** mark entity unavailable when coordinator data is None ([#63](https://github.com/SSmale/Duux-Home-Assistant/issues/63)) ([#65](https://github.com/SSmale/Duux-Home-Assistant/issues/65)) ([#67](https://github.com/SSmale/Duux-Home-Assistant/issues/67)) ([2bd3907](https://github.com/SSmale/Duux-Home-Assistant/commit/2bd39071f9ffe8a4b36b4be063b228d4d1b3d360))

## [2.10.0-alpha.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.9.0...v2.10.0-alpha.1) (2026-06-12)

### Added

* adds support for the beam mini ([0d423fb](https://github.com/SSmale/Duux-Home-Assistant/commit/0d423fb6d03c57e6bd9c93055d0cca901397e4e7))
* code issue tidy up ([000cea9](https://github.com/SSmale/Duux-Home-Assistant/commit/000cea9058726ec77a334466c2e877f3bd1a6564))
* more features of the Beam implemented ([83fcab8](https://github.com/SSmale/Duux-Home-Assistant/commit/83fcab84256a4bfbaa7882416be1e5943ee87498))

### Fixed

* adds a new base class for dehumidifier and humidifier ([570a4c6](https://github.com/SSmale/Duux-Home-Assistant/commit/570a4c649d6ef062f319a68d10d0c46f64ab3764))
* **climate, humidifier:** mark entity unavailable when coordinator data is None ([#63](https://github.com/SSmale/Duux-Home-Assistant/issues/63)) ([#65](https://github.com/SSmale/Duux-Home-Assistant/issues/65)) ([#67](https://github.com/SSmale/Duux-Home-Assistant/issues/67)) ([2bd3907](https://github.com/SSmale/Duux-Home-Assistant/commit/2bd39071f9ffe8a4b36b4be063b228d4d1b3d360))
* the import was needed for the Bora ([60ca64d](https://github.com/SSmale/Duux-Home-Assistant/commit/60ca64dfb25f0c1ab022ea16e27cf862c0223536))
* used the HA import for the mode ([a974655](https://github.com/SSmale/Duux-Home-Assistant/commit/a974655f36a3e62b2158b9a0f9691fac2e812f66))

## [2.10.0-pre-44.3](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.10.0-pre-44.2...v2.10.0-pre-44.3) (2026-06-12)

### Fixed

* manifest order ([30a56c1](https://github.com/SSmale/Duux-Home-Assistant/commit/30a56c1429665f470c44fabd4452504fa7dd8be6))

## [2.10.0-pre-44.2](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.10.0-pre-44.1...v2.10.0-pre-44.2) (2026-06-12)

### Fixed

* fixes merge issue ([da09935](https://github.com/SSmale/Duux-Home-Assistant/commit/da09935bd5e3da98dfd8e702a1f12887ce346ef1))

## [2.10.0-pre-44.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.9.0...v2.10.0-pre-44.1) (2026-06-12)

### Added

* adds error switch and fixes diagnostics ([8c8e0d2](https://github.com/SSmale/Duux-Home-Assistant/commit/8c8e0d2d2c5f5206845bc744a52b0a16c9326d3c))

### Fixed

* **climate, humidifier:** mark entity unavailable when coordinator data is None ([#63](https://github.com/SSmale/Duux-Home-Assistant/issues/63)) ([#65](https://github.com/SSmale/Duux-Home-Assistant/issues/65)) ([#67](https://github.com/SSmale/Duux-Home-Assistant/issues/67)) ([2bd3907](https://github.com/SSmale/Duux-Home-Assistant/commit/2bd39071f9ffe8a4b36b4be063b228d4d1b3d360))

## [2.9.1-pre-65.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.9.0...v2.9.1-pre-65.1) (2026-06-12)

### Fixed

* **climate, humidifier:** mark entity unavailable when coordinator data is None ([#63](https://github.com/SSmale/Duux-Home-Assistant/issues/63)) ([#65](https://github.com/SSmale/Duux-Home-Assistant/issues/65)) ([af9e3ac](https://github.com/SSmale/Duux-Home-Assistant/commit/af9e3ace76fbc4bd60b8b735259db4c2254a4fd3))

## [2.9.0](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.8.0...v2.9.0) (2026-06-12)

### Added

* Updated loglevel for authentication ([#74](https://github.com/SSmale/Duux-Home-Assistant/issues/74)) ([6251e73](https://github.com/SSmale/Duux-Home-Assistant/commit/6251e732d27169d04efbdf63ddbafc3d5abcb7e8)), closes [#59](https://github.com/SSmale/Duux-Home-Assistant/issues/59)

## [2.8.0](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.7.0...v2.8.0) (2026-06-12)

### Added

* Updated loglevel for authentication ([#74](https://github.com/SSmale/Duux-Home-Assistant/issues/74)) ([#75](https://github.com/SSmale/Duux-Home-Assistant/issues/75)) ([4c482af](https://github.com/SSmale/Duux-Home-Assistant/commit/4c482af64c0481fe9830957ed912c714bac11eb7)), closes [#59](https://github.com/SSmale/Duux-Home-Assistant/issues/59)

## [2.7.0](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.6.1...v2.7.0) (2026-06-03)

### Added

* add Duux Bright 2 air purifier support ([#71](https://github.com/SSmale/Duux-Home-Assistant/issues/71)) ([#72](https://github.com/SSmale/Duux-Home-Assistant/issues/72)) ([ca7efef](https://github.com/SSmale/Duux-Home-Assistant/commit/ca7efef01cd42661eff3389faecb34081e07ca8a))

## [2.7.0-pre-71.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.6.1...v2.7.0-pre-71.1) (2026-06-03)

### Added

* add Duux Bright 2 air purifier support ([#71](https://github.com/SSmale/Duux-Home-Assistant/issues/71)) ([4ac3244](https://github.com/SSmale/Duux-Home-Assistant/commit/4ac324488f2a7526300425338bc6608902d1bd46))

## [2.6.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.6.0...v2.6.1) (2026-03-12)

### Fixed

* reduce logging level for api sync ([822bcd2](https://github.com/SSmale/Duux-Home-Assistant/commit/822bcd24d8cad9c3be7709f3154184aad0a90595))

## [2.6.0](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.5.1...v2.6.0) (2026-02-13)

### Added

* adds support for the Duux edge 2000 ([#47](https://github.com/SSmale/Duux-Home-Assistant/issues/47)) ([bd8c070](https://github.com/SSmale/Duux-Home-Assistant/commit/bd8c0707bba6850e671672b8efe90dfe75a462ff))

## [2.6.0-pre-45.2](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.6.0-pre-45.1...v2.6.0-pre-45.2) (2026-02-13)

### Added

* adds heater to the entity checkers ([a6c75bd](https://github.com/SSmale/Duux-Home-Assistant/commit/a6c75bd798d9bb997d7e8ba18810a4c39a3df319))

## [2.6.0-pre-45.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.5.1...v2.6.0-pre-45.1) (2026-02-13)

### Added

* adds support for the Duux edge 2000 ([a58a3be](https://github.com/SSmale/Duux-Home-Assistant/commit/a58a3be004203d741da63d88ced0b9c7d88fc0a6))

## [2.5.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.5.0...v2.5.1) (2026-01-23)

### Fixed

* uses the yaml forms for auto population ([2b9b652](https://github.com/SSmale/Duux-Home-Assistant/commit/2b9b652499b8dc38394d2978bee54ea8a1a2eebe))

## [2.5.0](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.4.1...v2.5.0) (2026-01-23)

* adds in the other currently know type ids for heaters ([d7dcf94](https://github.com/SSmale/Duux-Home-Assistant/commit/d7dcf944023ca8988e77c337080b274594f71e42))

## [2.3.1](https://github.com/SSmale/Duux-Home-Assistant/compare/v2.3.0...v2.3.1) (2026-01-17)

### Fixed

* Threesixty heat modes ([#14](https://github.com/SSmale/Duux-Home-Assistant/issues/14)) ([3e9eac1](https://github.com/SSmale/Duux-Home-Assistant/commit/3e9eac1d41fe54e6d5a4e64205780bd18d48fa3c))

## [1.0.0] - 2025-10-15

### Added

* Initial release

* Climate entity support for Duux Edge heaters
* Temperature control (5-36°C)
* Three preset modes (Low, Boost, High)
* Night mode support
* Auto-discovery of devices
* HACS support
* Configuration flow via UI

### Known Issues

* None

## Future Plans

* [ ] Add sensor entities for power consumption
* [ ] Local API support (if available)
* [ ] Energy dashboard integration




















