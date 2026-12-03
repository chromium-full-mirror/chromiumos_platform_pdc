**Realtek F/W Release Notes**

**Project name: Skywalker**

**Version: 16.22.4**

**Release Date: 2026/11/30**

**File name: rts5453P_Google_Skywalker_V16.22.4_20261130.bin**

**Check sum: 0x00F068EB**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v0.69.4, change version to v16.22.4

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   N/A

**Known Issues**

-   Known issues 1: https://partnerissuetracker.corp.google.com/u/1/issues/544832248 - U4 function is lost after S5 to S0 with the OWCTB4DKG11P dock, caused by the S5 resume re-enter mode change.

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.69.4**

**Release Date: 2026/11/30**

**File name: rts5453P_Google_Skywalker_V0.69_20261130.bin**

**Check sum: 0x00F0B722**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   https://partnerissuetracker.corp.google.com/u/1/issues/538251933 - Added ability to set the priority of enter mode through config.

**Impacts/Changes**

-   https://partnerissuetracker.corp.google.com/u/1/issues/544832248 - Adjust S5 resume to use re-enter mode instead of re-connect.
    -   This change may cause capability issues. With the OWCTB4DKG11P dock, U4 function is lost after S5 to S0.

-   Performance Improvement: N/A

**Bug Fixes**

-   https://partnerissuetracker.corp.google.com/u/1/issues/553203114 - Fix the issue where connecting SNK-DTS to a non-CCD port affects system boot.

-   https://partnerissuetracker.corp.google.com/u/1/issues/545482676 - Fix the issue where SET_TPC_RP causes disconnection.

**Known Issues**

-   Known issues 1: https://partnerissuetracker.corp.google.com/u/1/issues/544832248 - U4 function is lost after S5 to S0 with the OWCTB4DKG11P dock, caused by the S5 resume re-enter mode change.

**Workarounds**

-   Workaround 1: N/A

***

**Version: 16.21.4**

**Release Date: 2026/09/04**

**File name: rts5453P_Google_Skywalker_V16.21.4_20260904.bin**

**Check sum: 0x00F1A0D2**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v0.68.4, change version to v16.21.4

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   N/A

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.68.4**

**Release Date: 2026/09/04**

**File name: rts5453P_Google_Skywalker_V0.68_20260904.bin**

**Check sum: 0x00F0C1CA**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   https://partnerissuetracker.corp.google.com/u/1/issues/399666872 - Fix the issue where repeatedly setting Debug mode causes the SBU path to temporarily reset.

-   https://partnerissuetracker.corp.google.com/u/1/issues/440015048 - Added the function to disable the redriver when in UFP mode.

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 16.20.4**

**Release Date: 2026/08/19**

**File name: rts5453P_Google_Skywalker_V16.20.4_20260819.bin**

**Check sum: 0x00F109A8**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v0.67.4, change version to v16.20.4

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   N/A

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.67.4**

**Release Date: 2026/08/19**

**File name: rts5453P_Google_Skywalker_V0.67_20260819.bin**

**Check sum: 0x00F101F1**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   https://partnerissuetracker.corp.google.com/u/1/issues/548116006 - After fixing the force enable debug mode, there was an unexpected entry into power saving mode that led to the disconnection of the debug path.

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 16.19.4**

**Release Date: 2026/07/28**

**File name: rts5453P_Google_Skywalker_V16.19.4_20260728.bin**

**Check sum: 0x00F18CCC**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v0.66.4, change version to v16.19.4

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   N/A

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.66.4**

**Release Date: 2026/07/28**

**File name: rts5453P_Google_Skywalker_V0.66_20260728.bin**

**Check sum: 0x00EF1AE9**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   https://partnerissuetracker.corp.google.com/u/1/issues/525073582 - Fix the issue where the SBU MUX debug mode status returns an error.

-   https://partnerissuetracker.corp.google.com/u/1/issues/528209853 - Modify the behavior to a soft reset when the device violates the PD protocol during Vconn swap.

-   https://partnerissuetracker.corp.google.com/u/1/issues/528209853 - Fix the issue where the PD stops the alt flow when the discover ID command replies with NACK in the SOP'.


**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 16.18.4**

**Release Date: 2026/07/16**

**File name: rts5453P_Google_Skywalker_V16.18.4_20260716.bin**

**Check sum: 0x00F16E8A**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v0.65.4, change version to v16.18.4

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   N/A

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.65.4**

**Release Date: 2026/07/16**

**File name: rts5453P_Google_Skywalker_V0.65_20260716.bin**

**Check sum: 0x00EF6F51**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   https://partnerissuetracker.corp.google.com/u/1/issues/524185695 - Fix the issue where Set_VDO does not correctly fill the data into the 2.0 ID_header.

-   https://partnerissuetracker.corp.google.com/u/1/issues/533218649 - Fix the issue where SCP did not execute correctly.


**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 16.17.4**

**Release Date: 2026/07/07**

**File name: rts5453P_Google_Skywalker_V16.17.4_20260707.bin**

**Check sum: 0x00F0DACD**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v0.64.4, change version to v16.17.4

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   N/A

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.64.4**

**Release Date: 2026/07/07**

**File name: rts5453P_Google_Skywalker_V0.64_20260707.bin**

**Check sum: 0x00F06AE1**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   https://partnerissuetracker.corp.google.com/u/1/issues/525073582 - Fix the issue where the force debug path affects port A.

-   https://partnerissuetracker.corp.google.com/u/1/issues/529167621 - CTS fix side effect(v0.60.4), revert. (Ignore sink path command during hard reset state.)

-   https://partnerissuetracker.corp.google.com/u/1/issues/462303660 - Fix the issue where the SET_VDO for the ID header does not set the PD2.0 fields.

-   https://partnerissuetracker.corp.google.com/u/1/issues/515660370 - Correct the UCSI & RTK status for the issue of port partner misplacement.

-   https://partnerissuetracker.corp.google.com/u/1/issues/524185695 - Add set_VDO for UFP/DFP VDO.

-   https://partnerissuetracker.corp.google.com/u/1/issues/517007646 - Fix the issue where the dead battery flag is incorrectly set after updating FW with servo connection.

-   https://partnerissuetracker.corp.google.com/u/1/issues/530756087 - Fine-tune Vconn COP threshold

-   https://partnerissuetracker.corp.google.com/u/1/issues/488535211 - Add CTS solution.(QuadraMAX/LeCory)

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 16.16.4**

**Release Date: 2026/06/09**

**File name: rts5453P_Google_Skywalker_V16.16.4_20260609.bin**

**Check sum: 0x00F2753C**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v0.63.4, change version to v16.16.4

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   N/A

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.63.4**

**Release Date: 2026/06/09**

**File name: rts5453P_Google_Skywalker_V0.63_20260609.bin**

**Check sum: 0x00F2DBD7**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   https://partnerissuetracker.corp.google.com/u/1/issues/517007646 - Restored the behavior where tTypeCSinkWaitCap timeout triggers a hard reset.

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 16.15.4**

**Release Date: 2026/06/04**

**File name: rts5453P_Google_Skywalker_V16.15.4_20260604.bin**

**Check sum: 0x00F2C32A**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v0.62.4, change version to v16.15.4

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   N/A

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.62.4**

**Release Date: 2026/06/04**

**File name: rts5453P_Google_Skywalker_V0.62_20260604.bin**

**Check sum: 0x00F2A67C**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   https://partnerissuetracker.corp.google.com/u/1/issues/517007646 - Fixed an issue where both ports were not correctly reset after the PD FW update.

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 16.14.4**

**Release Date: 2026/05/27**

**File name: rts5453P_Google_Skywalker_V16.14.4_20260527.bin**

**Check sum: 0x00F2E19D**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v0.61.4, change version to v16.14.4

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   N/A

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.61.4**

**Release Date: 2026/05/27**

**File name: rts5453P_Google_Skywalker_V0.61.4_20260527.bin**

**Check sum: 0x00F2E933**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   https://partnerissuetracker.corp.google.com/u/1/issues/515635856 - Do not execute Dell dock WA when the adapter is connected.

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 16.13.4**

**Release Date: 2026/05/08**

**File name: rts5453P_Google_Skywalker_V16.13.4_20260508.bin**

**Check sum: 0x00F46BD5**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v0.60.4, change version to v16.13.4

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   N/A

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.60.4**

**Release Date: 2026/05/08**

**File name: rts5453P_Google_Skywalker_V0.60.4_20260508.bin**

**Check sum: 0x00F2BC44**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   https://partnerissuetracker.corp.google.com/u/1/issues/488535211 - Sync TBT/U4 CTS solution.

-   https://partnerissuetracker.corp.google.com/u/1/issues/489303123 - Add set_MAX_PDP command

-   https://partnerissuetracker.corp.google.com/u/1/issues/505297828 - Due to the abnormality caused in pixel phone, disable the TBT/U4 SSD workaround.


**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 16.12.4**

**Release Date: 2026/04/24**

**File name: rts5453P_Google_Skywalker_V16.12.4_20260424.bin**

**Check sum: 0x00F1EEC4**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v0.59.4, change version to v16.12.4

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   N/A

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 16.11.4**

**Release Date: 2026/04/24**

**File name: rts5453P_Google_Skywalker_V16.11.4_20260424.bin**

**Check sum: 0x00F2A16B**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v0.58.4, change version to v16.11.4

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   N/A

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.59.4**

**Release Date: 2026/04/23**

**File name: rts5453P_Google_Skywalker_V0.59.4_20260423.bin**

**Check sum: 0x00F2FEDB**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   https://partnerissuetracker.corp.google.com/u/1/issues/503381350 - Adjust the mode entry order.

**Impacts/Changes**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes**

-   https://partnerissuetracker.corp.google.com/u/1/issues/474393304 - Fix Dell dock compatibility issues.

-   https://partnerissuetracker.corp.google.com/u/1/issues/474122013 - Fix USB4 SSD compatibility issue.

-   https://partnerissuetracker.corp.google.com/u/1/issues/489303123 - Adjust the source_info content dynamically according to MAX PDP.

-   https://partnerissuetracker.corp.google.com/u/1/issues/490076666 - Fix the issue where a hard reset triggered when connecting SuzyQ causes the CCD to disconnect.

-   https://partnerissuetracker.corp.google.com/u/1/issues/495889691 - According to Intel's recommendation, add the behavior of executing safe mode after exit mode.

-   https://partnerissuetracker.corp.google.com/u/1/issues/496715885 - Fix the issue of the servo's LAN disconnection after a hard reset.

-   https://partnerissuetracker.corp.google.com/u/1/issues/497641469 - Optimize the access flow for Flash.

-   Optimize the SBU MUX to address the issue of temporary disconnection.

-   Fix CTS "COMMON.CHECK.PD.5#2" fail

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.58.4**

**Release Date: Date** : **2026/04/10**

**File name: rts5453P_Google_Skywalker_V0.58.4_20260410.bin**

**Check sum: 0x00F53E9B**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   N/A
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://partnerissuetracker.corp.google.com/u/1/issues/499104120> -  Enable ISP WRITE FLASH ADDR CHECK.


**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 16.10.4**

**Release Date: Date** : **2026/04/02**

**File name: rts5453P_Google_Skywalker_V16.10.4_20260402.bin**

**Check sum: 0x00F4390C**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v0.57.4, change version to v16.10.4

**Impacts/Changes**

-   N/A
-   Performance Improvement: N/A

**Bug Fixes**

-   N/A


**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.57.4**

**Release Date : 2026/03/31**

**File name: rts5453P_Google_Skywalker_V0.57_20260331.bin**

**Check sum: 0x00F3835B**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features:**

-   N/A

**Impacts/Changes:**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes:**

-   <https://partnerissuetracker.corp.google.com/u/1/issues/489303123> -  Fix the command to modify configuration settings.

-   Fix CTS Model_op related setting(CTS)

**Known Issues:**

-   Known issues 1: N/A

**Workarounds:**

-   Workaround 1: N/A

***

**Version: 16.9.4**

**Release Date: Date** : **2026/03/26**

**File name: rts5453P_Google_Skywalker_V16.9.4_20260326.bin**

**Check sum: 0x00F4C32A**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v0.56.4, change version to v16.9.4

**Impacts/Changes**

-   N/A
-   Performance Improvement: N/A

**Bug Fixes**

-   N/A


**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.56.4**

**Release Date : 2026/03/26**

**File name: rts5453P_Google_Skywalker_V0.56_20260326.bin**

**Check sum: 0x00F3A143**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features:**

-   N/A

**Impacts/Changes:**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes:**

-   <https://partnerissuetracker.corp.google.com/u/1/issues/489303123> -  Add a command to modify the config setting.(MAX PDP)


**Known Issues:**

-   Known issues 1: N/A

**Workarounds:**

-   Workaround 1: N/A

***

**Version: 0.55.4**

**Release Date : 2026/03/23**

**File name: rts5453P_Google_Skywalker_V0.55_20260323.bin**

**Check sum: 0x00F49C6D**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features:**

-   N/A

**Impacts/Changes:**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes:**

-   <https://partnerissuetracker.corp.google.com/u/1/issues/472943480> - During the reconnect process, it is necessary to assert the retimer reset IO.

-   <https://partnerissuetracker.corp.google.com/u/1/issues/491268030> - Correct the response issue with SVID support mode.

-   <https://partnerissuetracker.corp.google.com/u/1/issues/469193298> - Fix the issue where the retimer does not correctly set the cable speed after Discover mode in the SOP'.

-   Fix TEST.PD.PROT.SRC.4 Failed

-   Optimize CTS ALERT issue where after receiving an ALERT, PD does not send GET_STATUS within tSenderResponse.

**Known Issues:**

-   Known issues 1: <https://partnerissuetracker.corp.google.com/u/1/issues/454051281> - the alt mode data abnormal when connect StarTech TBT3 dock

**Workarounds:**

-   Workaround 1: -   <https://partnerissuetracker.corp.google.com/u/1/issues/453532107> - Add a behavior where the device initiates a reconnect when the PDO is updated to 3A and there is a TBT mode entry failure.

***

**Version: 0.54.4**

**Release Date : 2026/03/12**

**File name: rts5453P_Google_Skywalker_V0.54_20260312.bin**

**Check sum: 0x00F501C2**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features:**

-   N/A

**Impacts/Changes:**

-   N/A

-   Performance Improvement: N/A

**Bug Fixes:**

-   <https://partnerissuetracker.corp.google.com/u/1/issues/475131659> - Report to PMC as no data connection when using Charge only adapter/cable.

-   <https://partnerissuetracker.corp.google.com/u/1/issues/460286565> - Report to PMC as no data connection when using Charge only adapter/cable.

-   <https://partnerissuetracker.corp.google.com/u/1/issues/433963484> - Modify Mode entry when system system power state change

**Known Issues:**

-   Known issues 1: <https://partnerissuetracker.corp.google.com/u/1/issues/454051281> - the alt mode data abnormal when connect StarTech TBT3 dock

**Workarounds:**

-   Workaround 1: N/A

***

**Version: 16.8.4**

**Release Date: Date** : **2026/03/05**

**File name: rts5453P_Google_Skywalker_V16.7.4_20260225.bin**

**Check sum: 0x00F55C36**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v0.53.4, change version to v16.8.4

**Impacts/Changes**

-   N/A
-   Performance Improvement: N/A

**Bug Fixes**

-   N/A


**Known Issues**

-   Known issues 1: <https://partnerissuetracker.corp.google.com/u/1/issues/454051281> - the alt mode data abnormal when connect StarTech TBT3 dock

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.53.4**

**Release Date : 2026/03/05**

**File name: rts5453P_Google_Skywalker_V0.53_20260305.bin**

**Check sum: 0x00F4A347**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features:**

-   N/A

**Impacts/Changes:**

-   Default to disable the FRS feature to save code size.

-   Performance Improvement: N/A

**Bug Fixes:**

-   <https://partnerissuetracker.corp.google.com/u/1/issues/423846016> - When obtaining HPD information through DP config, also send an attention EVENT to the EC.

-   <https://partnerissuetracker.corp.google.com/u/1/issues/482256799> - Fix the issue of the CC RX buffer potentially overflowing during frequent CC commands.

-   <https://partnerissuetracker.corp.google.com/u/1/issues/472949540> - Adjust the source info content to match the spec definition.

-   Fix the issue where some states do not correctly send INIT parameters to the re-driver.

**Known Issues:**

-   Known issues 1: <https://partnerissuetracker.corp.google.com/u/1/issues/454051281> - the alt mode data abnormal when connect StarTech TBT3 dock

**Workarounds:**

-   Workaround 1: N/A

***

**Version: 16.7.4**

**Release Date: Date** : **2026/02/25**

**File name: rts5453P_Google_Skywalker_V16.7.4_20260225.bin**

**Check sum: 0x00F13925**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v0.52.4, change version to v16.7.4

**Impacts/Changes**

-   N/A
-   Performance Improvement: N/A

**Bug Fixes**

-   N/A


**Known Issues**

-   Known issues 1: <https://partnerissuetracker.corp.google.com/u/1/issues/454051281> - the alt mode data abnormal when connect StarTech TBT3 dock

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.52.4**

**Release Date: Date** : **2026/02/05**

**File name: rts5453P_Google_Skywalker_V0.52_20260205.bin**

**Check sum: 0x00F0CA90**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   N/A
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://partnerissuetracker.corp.google.com/u/1/issues/475118495> - Restore the function that store the set_RDO content in PD.

**Known Issues**

-   Known issues 1: <https://partnerissuetracker.corp.google.com/u/1/issues/454051281> - the alt mode data abnormal when connect StarTech TBT3 dock

**Workarounds**

-   Workaround 1: N/A

***

**Version: 16.6.4**

**Release Date: Date** : **2026/01/30**

**File name: rts5453P_Google_Skywalker_V16.6.4_20260130.bin**

**Check sum: 0x00F12433**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v0.51.4, change version to v16.6.4

**Impacts/Changes**

-   N/A
-   Performance Improvement: N/A

**Bug Fixes**

-   N/A


**Known Issues**

-   Known issues 1: <https://partnerissuetracker.corp.google.com/u/1/issues/454051281> - the alt mode data abnormal when connect StarTech TBT3 dock

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.51.4**

**Release Date: Date** : **2026/01/29**

**File name: rts5453P_Google_Skywalker_V0.51_20260129.bin**

**Check sum: 0x00F0DD55**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   N/A
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://partnerissuetracker.corp.google.com/u/1/issues/464098980> - Fix the issue where a misjudgment in modal operation leads to triggering a hard reset.

-   <https://partnerissuetracker.corp.google.com/u/1/issues/463611447> - Fix the issue where GPIO13 is incorrectly turned off despite force enabling the debug path.

-   <https://partnerissuetracker.corp.google.com/u/1/issues/454079946> - Fix SET_NEW_CAM to enter TBT fails to enter mode with cable.

-   <https://partnerissuetracker.corp.google.com/u/1/issues/477742362> - Fix the issue where GET_CURRENT_CAM does not return the correct content.

-   <https://partnerissuetracker.corp.google.com/u/1/issues/477741753> - Fix the issue where exit mode is continuously triggered after sending SET_NEW_CAM.


**Known Issues**

-   Known issues 1: <https://partnerissuetracker.corp.google.com/u/1/issues/454051281> - the alt mode data abnormal when connect StarTech TBT3 dock

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.49.4**

**Release Date: Date** : **2026/01/16**

**File name: rts5453P_Google_Skywalker_V0.49_20260116.bin**

**Check sum: 0x00F2D7B8**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   N/A
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://partnerissuetracker.corp.google.com/u/1/issues/464098980> - Fix the issue where PD does not properly return a ping status of error (0x03) when the SMBus command fails.

-   <https://partnerissuetracker.corp.google.com/u/1/issues/471345097> - Fix the issue of abnormal "request command" content in PD after a hard reset.

-   <https://partnerissuetracker.corp.google.com/u/1/issues/471345097> - Fix the issue where the "sink_path_status" and "supported_provider_capabilities_change" event bits were not properly set.

-   Fix the issue of unexpected disconnection caused by the EC sending the FRS enable command during the PR_SWAP process being executed by the PD.

**Known Issues**

-   Known issues 1: <https://partnerissuetracker.corp.google.com/u/1/issues/454051281> - the alt mode data abnormal when connect StarTech TBT3 dock

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.48.4**

**Release Date: Date** : **2026/01/02**

**File name: rts5453P_Google_Skywalker_V0.48_20260102.bin**

**Check sum: 0x00F2C495**

**Config Layout: ConfigLayout_google_20251114_V04.xlsx**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   N/A
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://partnerissuetracker.corp.google.com/u/1/issues/458484229> - Correct the "Connector Partner Flags" field in GET_CONNECTOR_STATUS.
-   <https://partnerissuetracker.corp.google.com/u/1/issues/460439795> - Report DATA_STATUS as 0 when connecting the adapter.
-   Improve the testing issues of Lecroy CTS TEST.PD.PROT.SRC.08.

**Known Issues**

-   Known issues 1: <https://partnerissuetracker.corp.google.com/u/1/issues/454051281> - the alt mode data abnormal when connect StarTech TBT3 dock

**Workarounds**

-   Workaround 1: N/A

***

**Version: 16.3.3**

**Release Date: Date** : **2025/10/28**

**File name: rts5453P_Google_Skywalker_V16.3.3_20251028.bin**

**Check sum: 0x00EFAFFA**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v16.2.3, change to signed the whole image. No any FW change.

**Impacts/Changes**

-   N/A
-   Performance Improvement: N/A

**Bug Fixes**

-   N/A

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.45.4**

**Release Date: Date** :**2025/11/19**

**File name: rts5453P_Google_Skywalker_V0.45_20251119.bin**

**Check sum: 0x00EE1544**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v16.2.3.
-   Support config setting “ConfigLayout_google_20251114_V04”, power supply mode config support.

**Impacts/Changes**

-   N/A
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://partnerissuetracker.corp.google.com/u/1/issues/398798943> - Fix set_USB for U4 mode enter flow.
-   <https://partnerissuetracker.corp.google.com/u/1/issues/396375125> - Fix  the issue  of GET_CURRENT_CAM & GET_CAPABILITY return data issue.
-   <https://partnerissuetracker.corp.google.com/u/1/issues/454051281> - Fix the issue of clearing SOP and SOP' data after correcting the error in SET_USB followed by GET_ALTERNATE_MODES.
-   <https://partnerissuetracker.corp.google.com/u/1/issues/450192747> - Fix DPAM issue
-   <https://partnerissuetracker.corp.google.com/u/1/issues/459593458> - Fix "Port present PDP" is not reported correctly issue
-   <https://partnerissuetracker.corp.google.com/u/1/issues/341120086> - Fix the issue where the PD does not refer to the data from Set_RDO when sending a request upon receiving a new source_cap.

**Known Issues**

-   Known issues 1: https://partnerissuetracker.corp.google.com/u/1/issues/454051281 - the alt mode data abnormal when connect StarTech TBT3 dock

**Workarounds**

-   Workaround 1: N/A


***

**Version: 16.2.3**

**Release Date: Date** : **2025/09/25**

**File name: rts5453P_Google_Skywalker_V16.2.3_20250925.bin**

**Check sum: 0x00EFAFCD**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Based on v0.44.3, change version to v16.2.3

**Impacts/Changes**

-   N/A
-   Performance Improvement: N/A

**Bug Fixes**

-   N/A

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.44.3**

**Release Date: Date** : **2025/09/23**

**File name: rts5453P_Google_Skywalker_V0.44_20250923.bin**

**Check sum: 0x00EEDB44**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   N/A
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/441901240> Fix S5 resume that PD didn’t set redriver for USB mode.

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.43.1**

**Release Date: Date** : **2025/09/10**

**File name: rts5453P_Google_Skywalker_V0.43_20250910.bin**

**Check sum: 0x00EF5F8B**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   <https://issuetracker.google.com/400552632> Update config layout to v0.3

**Impacts/Changes**

-   N/A
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/422114165> Fix CTS new item TEST.PD.PROT.SRC.3.14
-   <https://issuetracker.google.com/421989577> Redriver control cause S5 power consumption issue.

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.42.1**

**Release Date: Date** : **2025/08/21**

**File name: rts5453P_Google_Skywalker_V0.42_20250821.bin**

**Check sum: 0x00F050B0**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   N/A
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/405147959> Issues with SET_NEW_CAM command
-   <https://issuetracker.google.com/405140918> Issues with GET_ALTERNATE_MODE command

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.41.1**

**Release Date: Date** : **2025/07/29**

**File name: rts5453P_Google_Skywalker_V0.41_20250729.bin**

**Check sum: 0x00EFB66B**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Enable ISP Authentication and Key Rotation function
-   Add anti-rollback mechanism
    -   If the current major version is \>=16, anti-rollback is in effect and the new major version must be equal to or greater than the current major version
-   Bypass Config section to avoid ISP validation failure due to authentication function
-   Add support for "PD Extended message" in PDC - Get_battery_status/Get_battery_cap support

**Impacts/Changes**

-   <https://issuetracker.google.com/412291685> Add support for "PD Extended message" in PDC
-   Modify PD version from 3.1.1.6 to 3.2.1.1
-
-   Performance Improvement: N/A

**Bug Fixes**

-   N/A

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.40.1**

**Release Date: Date** : **2025/06/25**

**File name: rts5453P_Google_Skywalker_V0.40_20250625.bin**

**Check sum: 0x00F09F1D**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Enable ISP Authentication and Key Rotation function
-   Add anti-rollback mechanism
    -   If the current major version is \>=16, anti-rollback is in effect and the new major version must be equal to or greater than the current major version
-   Bypass Config section to avoid ISP validation failure due to authentication function
-   Add USB4 support on configuration.
-   <https://issuetracker.google.com/412291685> Project Lotso: Add support for "PD Extended message" in PDC
    -   Add support set_bat_cap/set_bat_stauts command
-

**Impacts/Changes**

-   <https://issuetracker.google.com/419294299> Add USB4 support on configuration
-   <https://issuetracker.google.com/378751852> Use in-band I2C command instead of GPIO17 for S5 detection
-   <https://issuetracker.google.com/416665749> Add option in config to disable 5V restriction for single port PDC
    -   PDC will require 5V only. Let EC set sink PDO to request HV
-   <https://issuetracker.google.com/425580154> skywalker: rt54xx: \`UCSI_GET_CAPABILITY\` incorrectly reports no support for Get Attention VDO
    -   Modify bmOptionalFeatures as suggested
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/405147959> Issues with SET_NEW_CAM command
-   <https://issuetracker.google.com/405140918> Issues with GET_ALTERNATE_MODE command
-   <https://issuetracker.google.com/422338730> Project Pujjocento/Pujjocenlo: (C1 port)The external monitor displays no image with AC and external monitor both plugged in dongle. (FR: 2/2 by DUT, 10/10 by cycles)
    -   Fix system state change will not config redriver issue.
-   Fix CTS item TEST.PD.PROT.ALL.1

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.39.1**

**Release Date: Date** : **2025/05/7**

**File name: rts5453P_Google_Skywalker_V0.39_20250507.bin**

**Check sum: 0x00EF349B**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Enable ISP Authentication and Key Rotation function
-   Add anti-rollback mechanism
    -   If the current major version is \>=16, anti-rollback is in effect and the new major version must be equal to or greater than the current major version
-   Bypass Config section to avoid ISP validation failure due to authentication function

**Impacts/Changes**

-   Impacted functions 1: Enable a flag to block flash write command after SMBUS_ISP_VALIDATION succeed in the FW, and this flag will be disabled after reboot.
-   Impacted functions 2: Fully disable support for the CC update interface
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/380380532> Ongoing RTS5453P and RTS5452P firmware for Skywalker

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 1.71.1**

**Release Date: Date** : **2025/04/130**

**File name: rts5453P_Google_Skywalker_V1.71_20250430_testOnly.bin**

**Check sum: 0x00F5C6BE**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   Impacted functions 1: Fix debug path disconnect issue when receive set_ccom twice.
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/399666872> Realtek PDC: Add I2C command for changing SBU Mux connection

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

-   Workaround 1: N/A

***

**Version: 0.38.1**

**Release Date: Date** : **2025/03/24**

**File name: rts5453P_Google_Skywalker_V0.38_20250324.bin**

**Check sum: 0x00EEB670**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Enable ISP Authentication and Key Rotation function
-   Add anti-rollback mechanism
    -   If the current major version is \>=16, anti-rollback is in effect and the new major version must be equal to or greater than the current major version
-   Bypass Config section to avoid ISP validation failure due to authentication function

**Impacts/Changes**

-   Impacted functions 1: Enable a flag to block flash write command after SMBUS_ISP_VALIDATION succeed in the FW, and this flag will be disabled after reboot.
-   Impacted functions 2: Fully disable support for the CC update interface
-   Performance Improvement: N/A

**Bug Fixes**

<https://issuetracker.google.com/377450356> Ongoing RTS5453P firmware for Hylia

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

Workaround 1: N/A

***

**Version: 1.69.1**

**Release Date: Date** : **2025/03/19**

**File name: rts5453P_Google_Skywalker_V1.69_20250319_TestOnly.bin**

**Check sum: 0x00F66AAB**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   Impacted functions 1: Remove unnecessary reset behavior for the internal register when TPC operation mode is set by SMBus command.
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/399666872> Realtek PDC: Add I2C command for changing SBU Mux connection

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

Workaround 1: N/A

***

**Version: 1.68.1**

**Release Date: Date** : **2025/03/18**

**File name: rts5453P_Google_Skywalker_V1.68_20250318_TestOnly.bin**

**Check sum: 0x00F6690C**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   Impacted functions 1: Fix the sink path polarity bug when sent FORCE_SET_POWER_SWITCH command
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/399666872> Realtek PDC: Add I2C command for changing SBU Mux connection

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

Workaround 1: N/A

***

**Version: 1.67.1**

**Release Date: Date** : **2025/03/11**

**File name: rts5453P_Google_Skywalker_V1.67_20250311_TestOnly.bin**

**Check sum: 0x00F51086**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Add SBU_MUX_DEBUG_CONTROL I2C command to force switch SBU Mux to debug path
    -   Enable command: {0x30 0x01 0x01}, connect the debug path in the SBU mux, even if no debug-accessory is detected.
    -   Disable command: {0x30 0x01 0x00}, SBU MUX return to the original state
    -   Indicate current mux mode in byte39 (after Project name bytes) of the GET_IC_Status.

**Impacts/Changes**

-   Impacted functions 1: Always exit power saving when switching SBU MUX to debug path and disable interrupt when sent this SBU_MUX_DEBUG_CONTROL command
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/399666872> Realtek PDC: Add I2C command for changing SBU Mux connection

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

Workaround 1: N/A

***

**Version: 1.66.1**

**Release Date: Date** : **2025/03/10**

**File name: rts5453P_Google_Skywalker_V1.66_20250310_TestOnly.bin**

**Check sum: 0x00F6194B**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Add I2C command to force switch SBU Mux to debug path
    -   Enable command: {0x30 0x01 0x01}, connect the debug path in the SBU mux, even if no debug-accessory is detected.
    -   Disable command: {0x30 0x01 0x00}, SBU MUX return to the original state
    -   Indicate current mux mode in byte39 (after Project name bytes) of the GET_IC_Status.

**Impacts/Changes**

-   Impacted functions 1: Always exit power saving when switching SBU MUX to debug path
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/399666872> Realtek PDC: Add I2C command for changing SBU Mux connection

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

Workaround 1: N/A

***

**Version: 1.65.1**

**Release Date: Date** : **2025/03/07**

**File name: rts5453P_Google_Skywalker_V1.65_20250307_TestOnly.bin**

**Check sum: 0x00F5FF95**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Add I2C command to force switch SBU Mux to debug path
    -   Enable command: {0x30 0x01 0x01}, connect the debug path in the SBU mux, even if no debug-accessory is detected.
    -   Disable command: {0x30 0x01 0x00}, SBU MUX return to the original state
    -   Indicate current mux mode in byte39 (after Project name bytes) of the GET_IC_Status.

**Impacts/Changes**

-   Impacted functions 1: Always exit power saving when switching SBU MUX to debug path
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/399666872> Realtek PDC: Add I2C command for changing SBU Mux connection

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

Workaround 1: N/A

***

**Version: 1.64.1**

**Release Date: Date** : **2025/03/06**

**File name: rts5453P_Google_Skywalker_V1.64_20250306_TestOnly.bin**

**Check sum: 0x00F6AC74**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Add I2C command to force switch SBU Mux to debug path
    -   Enable command: {0x30 0x01 0x01}, connect the debug path in the SBU mux, even if no debug-accessory is detected.
    -   Disable command: {0x30 0x01 0x00}, SBU MUX return to the original state

**Impacts/Changes**

-   Impacted functions 1: Always exit power saving when switching SBU MUX to debug path
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/399666872> Realtek PDC: Add I2C command for changing SBU Mux connection

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

Workaround 1: N/A

***

**Version: 1.63.1**

**Release Date: Date** : **2025/03/03**

**File name: rts5453P_Google_Skywalker_V1.63_20250303_TestOnly.bin**

**Check sum: 0x00FB0F8C**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Switch SBU MUX to debug path as default and switch to AUX path when entered DP alt mode

**Impacts/Changes**

-   Impacted functions 1: Always exit power saving for switching SBU MUX to debug path as default.
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/322898841> Config file proposed by Realtek

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

Workaround 1: N/A

***

**Version: 1.62.1**

**Release Date: Date** : **2025/02/24**

**File name: rts5453P_Google_Skywalker_V1.62_20250224_TestOnly.bin**

**Check sum: 0x00F59D8F**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   Impacted functions 1: Add the sink path polarity setting in the config file
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/322898841> Config file proposed by Realtek

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

Workaround 1: N/A

***

**Version: 1.61.1**

**Release Date: Date** : **2025/01/16**

**File name: rts5453P_Google_Skywalker_V1.61_20250116_TestOnly.bin**

**Check sum: 0x00F51BC8**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   Impacted functions 1: Disable ISP Authentication and Enable CC update function, this bridge test FW is used to update old FW that was signed the whole FW image
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/380380532> Ongoing RTS5453P and RTS5452P firmware for Skywalker

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

Workaround 1: N/A

***

**Version: 0.37.1**

**Release Date: Date** : **2025/01/13**

**File name: rts5453P_Google_Skywalker_V0.37_20250113.bin**

**Check sum: 0x00F094D6**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Enable ISP Authentication and Key Rotation function
-   Add anti-rollback mechanism
    -   If the current major version is \>=16, anti-rollback is in effect and the new major version must be equal to or greater than the current major version
-   Bypass Config section to avoid ISP validation failure due to authentication function

**Impacts/Changes**

-   Impacted functions 1: Enable a flag to block flash write command after SMBUS_ISP_VALIDATION succeed in the FW, and this flag will be disabled after reboot.
-   Impacted functions 2: Fully disable support for the CC update interface
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/380380532> Ongoing RTS5453P and RTS5452P firmware for Skywalker
-   <https://issuetracker.google.com/377400612> Implement anti-rollback mechanism

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

Workaround 1: N/A

***

**=====================================================================**

**Version: 1.60.1**

**Release Date: Date** : **2024/12/20**

**File name: rts5453P_Google_Skywalker_V1.60_20241217_TestOnly.bin**

**Check sum: 0x00F4C60D**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   Impacted functions 1: Impacted functions 1: Fix the I2C address strapping, the single-port PMC I2C address change to Raddr +2
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/380380532> Ongoing RTS5453P and RTS5452P firmware for Skywalker
-   <https://issuetracker.google.com/343968630> RTS5453P: Enable I2C address strapping in RW FW

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

Workaround 1: N/A

***

**Version: 1.58.1**

**Release Date: Date** : **2024/12/17**

**File name: rts5453P_Google_Skywalker_V1.58_20241217_TestOnly.bin**

**Check sum: 0x00F50087**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   N/A

**Impacts/Changes**

-   Impacted functions 1: Impacted functions 1: Fix the I2C address strapping, the single-port EC I2C address change to Raddr (use Port B address)
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/380380532> Ongoing RTS5453P and RTS5452P firmware for Skywalker
-   <https://issuetracker.google.com/343968630> RTS5453P: Enable I2C address strapping in RW FW

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

Workaround 1: N/A

***

**Version: 1.54.1**

**Release Date: Date** : **2024/12/05**

**File name: rts5453P_Google_Skywalker_V1.54_20241205_TestOnly.bin**

**Check sum: 0x00F54190**

**GPIO Configurations:**

|        | **Smbus Address** | **Retimer Address** | **PCH Address** | **Retimer PWR_EN** | **Retimer RESET_N** |
|--------|-------------------|---------------------|-----------------|--------------------|---------------------|
| **PA** | **0x67**          | **N/A**             | **0x69**        | **N/A**            | **N/A**             |
| **PB** | **0x66**          | **N/A**             | **0x68**        | **N/A**            | **N/A**             |

**New Features**

-   Enable I2C address strapping
-   Implement 50 commnads to support mux/redriver control in config file
-   Add GET_CAM_CS UCSI 3.0 command

**Impacts/Changes**

-   Impacted functions 1: Enable CC update function based on Hylia (Brox SKU1 V0.34)
-   Impacted functions 2: Switch debug path to SBU MUX of Port A or Port B based on port used field in the config file
-   Impacted functions 3: Request 5V only when dead battery mode for single port used.
-   Performance Improvement: N/A

**Bug Fixes**

-   <https://issuetracker.google.com/380380532> Ongoing RTS5453P and RTS5452P firmware for Skywalker
-   <https://issuetracker.google.com/343968630> RTS5453P: Enable I2C address strapping in RW FW
-   <https://issuetracker.google.com/376744805> Debug port for RTS5452 vs RTS5453

**Known Issues**

-   Known issues 1: N/A

**Workarounds**

Workaround 1: N/A
