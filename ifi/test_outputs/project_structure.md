# Primary Source Code - Project File Structure

**Generated:** November 12, 2025  
**Source:** `//project/ifi/source-code/Primary Source Code`

---

## Overview

This document represents the complete file structure of the VelociRater insurance rating system. The solution is a .NET-based web application with multiple supporting libraries for validation, configuration, feature flags, and business logic.

## Solution Structure

```
IFM.VR.sln
├── WebSystems_VelociRater/
│   ├── IFM.Common.InputValidation/
│   ├── IFM.PrimativeExtensions/
│   ├── IFM.VR.Common/
│   ├── IFM.VR.Configuration/
│   ├── IFM.VR.Flags/
│   ├── IFM.VR.Validation/
│   ├── IFM.VR.Web/
│   ├── IFM.Web.Modules/
│   └── VrTests/
├── .gitignore
├── .tfignore
├── NuGet.Config
├── README.md
└── WebEssentials2015-Settings.json
```

---

## 1. IFM.Common.InputValidation (C# Library)

**Purpose:** Common input validation utilities

### Structure
```
IFM.Common.InputValidation/
├── Properties/
│   └── AssemblyInfo.cs
├── CommonValidations.cs
├── IFM.Common.InputValidation.csproj
├── InputHelpers.cs
└── ReadMe.txt
```

---

## 2. IFM.PrimativeExtensions (VB.NET Library)

**Purpose:** Extension methods for primitive types

### Structure
```
IFM.PrimativeExtensions/
├── My Project/
│   ├── Application.Designer.vb
│   ├── Application.myapp
│   ├── AssemblyInfo.vb
│   ├── Resources.Designer.vb
│   ├── Resources.resx
│   ├── Settings.Designer.vb
│   └── Settings.settings
├── Converter.vb
├── IFM.PrimativeExtensions.vbproj
├── IFMExtensions.vb
└── ReadMe.txt
```

---

## 3. IFM.VR.Common (VB.NET Library)

**Purpose:** Common business logic and helper classes for VelociRater

### Structure
```
IFM.VR.Common/
├── ApplicantSearch/
│   └── ApplicantSearch.vb
│
├── Helpers/
│   ├── AllLines/
│   │   ├── BetterViewRatingHelper.vb
│   │   ├── CapeComRatingHelper.vb
│   │   ├── CleanseString.vb
│   │   ├── CommercialQuoteHelper.vb
│   │   ├── IRPM_ClasscodeCheck.vb
│   │   ├── IrpmVisibilityByClasscodeHelper.vb
│   │   └── RequiredEmailHelper.vb
│   │
│   ├── BOP/ (Business Owner's Policy)
│   │   ├── BOPNewCoEarthQuakeHelper.vb
│   │   ├── BopNewCoIRPMHelper.vb
│   │   ├── BopStpUwQuestionsHelper.vb
│   │   ├── ClassificationHelper.vb
│   │   ├── CyberCoverageHelper.vb
│   │   ├── MinBldgLimitsHelper.vb
│   │   ├── NaicsCodeHelper.vb
│   │   ├── OnePctWindHailLessorsRiskHelper.vb
│   │   ├── QueryHelper.vb
│   │   └── RemovePropDedBelow1k.vb
│   │
│   ├── CAP/ (Commercial Auto Policy)
│   │   ├── CAP_UMPDLimitsHelper.vb
│   │   ├── CAPCustomWrapOrPaintJobHelper.vb
│   │   ├── CAPDriverListHelper.vb
│   │   ├── CAPScheduledCredit.vb
│   │   ├── CompCollDeductibleHelper.vb
│   │   ├── Locations.vb
│   │   ├── RACASymbolHelper.vb
│   │   └── UM_UIM_UMPDHelper.vb
│   │
│   ├── CGL/ (Commercial General Liability)
│   │   ├── CGLMedicalExpensesExcludedClassCodesHelper.vb
│   │   ├── ClassCodeAssignmentHelper.vb
│   │   ├── ClassCodeHelper.vb
│   │   ├── CLIHelper.vb
│   │   ├── CommRiskGradeHelper.vb
│   │   ├── EPLIHelper.vb
│   │   ├── GenAggProducts3MHelper.vb
│   │   └── GenLiabilityPlusEnhancementEndorsement.vb
│   │
│   ├── CL/ (Commercial Lines)
│   │   ├── HotelMotelRemovedRisks.vb
│   │   └── YearBuiltValidationHelper.vb
│   │
│   ├── CPP/ (Commercial Package Policy)
│   │   ├── CIM_Building.vb
│   │   ├── CIMHelper.vb
│   │   ├── CPPCrimeClassCodeHelper.vb
│   │   ├── CyberCoverageHelper.vb
│   │   ├── FunctionalReplacementCostHelper.vb
│   │   ├── OwnerOccupiedPercentageFieldHelper.vb
│   │   ├── RemoveBuildingLevelDeductibleHelper.vb
│   │   └── UnScheduledMotorTruckCargoHelper.vb
│   │
│   ├── CPR/ (Commercial Property)
│   │   ├── CPR_CPP_BlanketRatingMessagingHelper.vb
│   │   ├── CPR_InflationGuardHelper.vb
│   │   ├── CPR_PropertyPlusEnhancementEndorsement.vb
│   │   ├── CPRBuildingClassCodeHelper.vb
│   │   ├── CPREQClassificationHelper.vb
│   │   ├── CPRRemovePropDedBelow1k.vb
│   │   ├── LocationWindHailHelper.vb
│   │   ├── PIOClassCodeHelper.vb
│   │   ├── PropertyAddressProtectionClassHelper.vb
│   │   ├── ValuationACVHelper.vb
│   │   └── WindHailDefaultingHelper.vb
│   │
│   ├── DFR/ (Dwelling Fire)
│   │   ├── DFRLossHistoryKillQuestionHelper.vb
│   │   ├── DFRStandaloneHelper.vb
│   │   ├── PolicyDeductibleNotLessThan1k.vb
│   │   └── UnderConstructionEndorsementWarningHelper.vb
│   │
│   ├── Endorsements/
│   │   └── EndorsementHelper.vb
│   │
│   ├── FARM/
│   │   ├── AcresOnlyHelper.vb
│   │   ├── AddlResidenceRentedToOthersHelper.vb
│   │   ├── CanineExclusionHelper.vb
│   │   ├── CosDamHiddenHelper.vb
│   │   ├── CosmeticDamageExclusionHelper.vb
│   │   ├── Farm_General.vb
│   │   ├── FarmAdditionalDwellingHelper.vb
│   │   ├── FarmAllStarHelper.vb
│   │   ├── FarmBlanketAcreageHelper.vb
│   │   ├── FarmBuildingHelper.vb
│   │   ├── FarmBuildingtypeforbuildingHelper.vb
│   │   ├── FarmClueHelper.vb
│   │   ├── FarmCustomFeeding.vb
│   │   ├── FarmExtenderHelper.vb
│   │   ├── FarmPersonalLiabilityGL9Helper.vb
│   │   ├── FarmPersonalPropertyHelper.vb
│   │   ├── FarmSummaryHelper.vb
│   │   ├── GasBreakageForCabsHelper.vb
│   │   ├── ILMineSusidenceHelper.vb
│   │   ├── IndividualLegalEntityHelper.vb
│   │   ├── LiabilityEnhancement1MHelper.vb
│   │   ├── MiscFarmPersPropHelper.vb
│   │   ├── OutbuildingLivingQuartersHelper.vb
│   │   ├── PeakSeasonHelper.vb
│   │   ├── PollutionLiability1MHelper.vb
│   │   ├── PrivatePowerPolesHelper.vb
│   │   ├── QueryHelper.vb
│   │   ├── RefFoodSpoilageHelper.vb
│   │   ├── ResidentNameHelper.vb
│   │   ├── SwimmingPoolUnitsHelper.vb
│   │   ├── TownshipLookup.vb
│   │   ├── TrampolineUnitsHelper.vb
│   │   ├── UndergroundServiceLineHelper.vb
│   │   └── WoodburningStoveHelper.vb
│   │
│   ├── HOM/ (Homeowners)
│   │   ├── AllHomeRatingHelper.vb
│   │   ├── BuildingFactorHelper.vb
│   │   ├── CovALimitIncreaseHelper.vb
│   │   ├── FamilyCyberDateHelper.vb
│   │   ├── FamilyCyberProtectionHelper.vb
│   │   ├── HOM_General.vb
│   │   ├── HomAppGapCoveragesHelper.vb
│   │   ├── HOMCreditFactors.vb
│   │   ├── HOMDwellingAgeHelper.vb
│   │   ├── HOMExistingAutoHelper.vb
│   │   ├── HomSectionCoverage.vb
│   │   ├── HOMSummaryHelper.vb
│   │   ├── HOMTheftOfFirearmsIncrease.vb
│   │   ├── HOMTheftOfJewelryIncrease.vb
│   │   ├── LossHistoryHelper_HOM.vb
│   │   ├── LossHistoryKillQuestionHelper.vb
│   │   ├── PolicyDeductibleNotLessThan1kHelper.vb
│   │   ├── RemoveValidationsHelper.vb
│   │   ├── StructureTypeManufactureHelper.vb
│   │   ├── UnitOwnersRentaltoOthers.vb
│   │   └── WaterBackupDateCrossing.vb
│   │
│   ├── MultiState/
│   │   ├── General.vb
│   │   ├── GlClassifications.vb
│   │   ├── Locations.vb
│   │   └── Vehicles.vb
│   │
│   ├── PPA/ (Personal Package Auto)
│   │   ├── AutoSymbolHelpers.vb
│   │   ├── CollisionAndUMPD.vb
│   │   ├── CustomEquipmentHelper.vb
│   │   ├── DriverListHelper.vb
│   │   ├── MakeModelListLookup.vb
│   │   ├── MVRHelper.vb
│   │   ├── NewRAPASymbolsHelper.vb
│   │   ├── PolicyTrainingFeeHelper.vb
│   │   ├── PPA_General.vb
│   │   ├── PPA_Payplans.vb
│   │   ├── PrefillHelper.vb
│   │   ├── PriorBiHelper.vb
│   │   ├── RccOptionHelper.vb
│   │   ├── StatePoliceFundHelper.vb
│   │   ├── TransportationExpenseHelper.vb
│   │   ├── UMPDLimitsHelper.vb
│   │   ├── VehicleLookupPopupHelper.vb
│   │   ├── VinLookup.vb
│   │   └── YMMLookup.vb
│   │
│   ├── WCP/ (Workers Compensation)
│   │   ├── QueryHelper.vb
│   │   └── WCPClassCodeHelper.vb
│   │
│   └── (Root Helper Files)
│       ├── AdditionalInterest.vb
│       ├── AgencyProducers.vb
│       ├── AvailabilityByDateOrVersion.vb
│       ├── BlanketHelper_CPR_CPP.vb
│       ├── BuildingsHelper.vb
│       ├── ComparativeRaterRedirect.vb
│       ├── DumpQuoteXML.vb
│       ├── EFTHelper.vb
│       ├── EnumsHelper.vb
│       ├── FileUploadHelper.vb
│       ├── GenericHelper.vb
│       ├── GetCityCountyFromZipCode.vb
│       ├── IntegrationHelper.vb
│       ├── LOBHelper.vb
│       ├── MineSubsidenceHelper.vb
│       ├── NewCompanyIdHelper.vb
│       ├── NewFlagItem.vb
│       ├── ProtectionClassLookupHelper.vb
│       ├── QuickQuoteObjectHelper.vb
│       ├── RvWaterCraftHelper.vb
│       ├── SPManager.vb
│       ├── States.vb
│       ├── VehicleClassCodeLookup.vb
│       ├── WaterCraftOperatorHelper.vb
│       ├── WebValidationItem.vb
│       └── WindHailHelper.vb
│
├── IRPMData/
│   └── IRPMData.vb
│
├── My Project/
│   ├── Application.Designer.vb
│   ├── Application.myapp
│   ├── AssemblyInfo.vb
│   ├── Resources.Designer.vb
│   ├── Resources.resx
│   ├── Settings.Designer.vb
│   └── Settings.settings
│
├── PrintHistories/
│   └── PrintHistories.vb
│
├── Properties/
│   ├── AssemblyInfo.cs
│   └── AssemblyInfo.tt
│
├── QuoteSave/
│   └── QuoteSaveHelpers.vb
│
├── QuoteSearch/
│   ├── ClientSearch.vb
│   ├── QuoteSearcher.vb
│   └── QuotingStats.vb
│
├── Scripts/
│   ├── Chart.js
│   └── Chart.min.js
│
├── ThirdPartyReporting/
│   └── ThirdPartyReporting.vb
│
├── UWQuestions/
│   ├── LOB/
│   │   └── DFR_UnderwritingQuestionService.vb
│   ├── UnderwriterQuestionsService.vb
│   ├── UnderwritingQuestionServiceFactory.vb
│   ├── UnderwritingQuestionsService.vb
│   └── UWQuestions.vb
│
├── Workflow/
│   └── Workflow.vb
│
├── app.config
├── IFM.VR.Common.vbproj
├── ListLibrary.vb
├── packages.config
├── VRFeatures.vb
└── WaterCraftOperatorHelper.vb
```

---

## 4. IFM.VR.Configuration (C# Library)

**Purpose:** Configuration management extensions

### Structure
```
IFM.VR.Configuration/
├── Extensions/
│   └── AppSettings.cs
└── IFM.VR.Configuration.csproj
```

---

## 5. IFM.VR.Flags (C# Library)

**Purpose:** Feature flag system

### Structure
```
IFM.VR.Flags/
├── App/
│   └── DependencyInjection.cs
├── LOB/
│   └── PPA.cs
├── CompareFlag.cs
├── Fluent.cs
├── IFeatureFlag.cs
├── IFM.VR.Flags.csproj
├── ListFlag.cs
└── VersionByDateFlag.cs
```

---

## 6. IFM.VR.Validation (C# Library)

**Purpose:** Object validation for all lines of business

### Structure
```
IFM.VR.Validation/
├── ObjectValidation/
│   ├── AllLines/
│   │   ├── AddressValidator.cs
│   │   ├── EmailValidator.cs
│   │   ├── EndorsementValidator.cs
│   │   ├── NameValidator.cs
│   │   ├── PhonesValidator.cs
│   │   └── VoiceOfCustomerValidator.cs
│   │
│   ├── CommLines/
│   │   └── LOB/
│   │       ├── BOP/
│   │       │   └── PolicyLevelValidations.cs
│   │       ├── CAP/
│   │       │   ├── AdditionalInterestListValidator.cs
│   │       │   ├── PolicyLevelValidations.cs
│   │       │   └── VINValidator.cs
│   │       ├── CGL/
│   │       │   ├── CGL_PolicyCoveragesValidator.cs
│   │       │   ├── GeneralInformationValidator.cs
│   │       │   └── PolicyLevelValidations.cs
│   │       ├── CPP/
│   │       │   └── PolicyLevelValidations.cs
│   │       ├── CPR/
│   │       │   └── PolicyLevelValidations.cs
│   │       └── WC/
│   │           └── PolicyLevelValidations.cs
│   │
│   ├── FarmLines/
│   │   ├── Buildings/
│   │   │   ├── FarmBuildingCoveragesValidator.cs
│   │   │   └── FarmBuildingValidator.cs
│   │   ├── AcreageOnlyValidator.cs
│   │   ├── CanineExclusion.cs
│   │   ├── IRPM_FarmValidator.cs
│   │   ├── LocationCoverageValidator.cs
│   │   ├── PersonalPropertyValidator.cs
│   │   ├── PolicyCoverageValidator.cs
│   │   ├── PolicyLevelValidation.cs
│   │   └── ResidentNameValidator.cs
│   │
│   ├── PersLines/
│   │   └── LOB/
│   │       ├── Common/
│   │       │   ├── AdditionalInterestListValidator.cs
│   │       │   ├── AdditionalInterestValidator.cs
│   │       │   ├── ApplicantListValidator.cs
│   │       │   ├── ApplicantValidator.cs
│   │       │   ├── BillingInformationValidator.cs
│   │       │   ├── EsignatureValidator.cs
│   │       │   ├── InsuredValidator.cs
│   │       │   ├── LossListValidator.cs
│   │       │   ├── LossValidator.cs
│   │       │   └── PriorCarrierValidator.cs
│   │       ├── DFR/
│   │       │   ├── ResidenceCoverageValidator.cs
│   │       │   └── UnderwritingQuestionValidator.cs
│   │       ├── HOM/
│   │       │   ├── AIRelativeValidator.cs
│   │       │   ├── AITrustValidator.cs
│   │       │   ├── AppGapCoveragesValidator.cs
│   │       │   ├── Coverages_Hom_Validator.cs
│   │       │   ├── CoveragesAddressValidator.cs
│   │       │   ├── FarmInfoValidator.cs
│   │       │   ├── HOMEmailValidator.cs
│   │       │   ├── IncreasedLimitValidator.cs
│   │       │   ├── InlandMarineListValidator.cs
│   │       │   ├── InlandMarineValidator.cs
│   │       │   ├── LocationAddressValidator.cs
│   │       │   ├── LocationMobileHomeValidator.cs
│   │       │   ├── LocationProtectionClassValidator.cs
│   │       │   ├── LocationResidenceValidator.cs
│   │       │   ├── Optional_Coverages_Hom_Validator.cs
│   │       │   ├── PropertyUpdatesValidator.cs
│   │       │   ├── PropertyValidator.cs
│   │       │   ├── RVWatercraftBoatMotorValidtor.cs
│   │       │   ├── RVWatercraftOperatorsValidator.cs
│   │       │   ├── RvWaterCraftValidator.cs
│   │       │   ├── SectionCoverageValidator.cs
│   │       │   ├── SectionIAddressValidator.cs
│   │       │   └── SectionIIAddressValidator.cs
│   │       └── PPA/
│   │           ├── DriverListValidator.cs
│   │           ├── DriverValidator.cs
│   │           ├── PolicyCoverageValidator.cs
│   │           ├── PolicyDriverLossesAndViolationValidator.cs
│   │           ├── ScheduledItemValidator_PPA.cs
│   │           ├── VehicleCoverageValidator.cs
│   │           ├── VehicleGaragingValidator.cs
│   │           ├── VehicleListValidator.cs
│   │           ├── VehicleValidator.cs
│   │           └── ViolationValidator.cs
│   │
│   ├── Umbrella/
│   │   └── PolicyLevelValidations.cs
│   │
│   ├── PolicyLevelValidator.cs
│   ├── ValidationItem.cs
│   └── ValidationItemList.cs
│
├── Properties/
│   └── AssemblyInfo.cs
│
├── Scripts/
│   ├── Chart.js
│   └── Chart.min.js
│
├── IFM.VR.Validation.csproj
├── libman.json
├── packages.config
├── ValidationBreadCrum.cs
├── VRGeneralValidations.cs
├── Web.config
├── web.config.profile.backup (1-3)
├── Web.Debug.config
└── Web.Release.config
```

---

## 7. IFM.VR.Web (Main Web Application - VB.NET)

**Purpose:** Main web application for VelociRater

### Structure Overview

The web application contains:
- **App_Start/** - Application startup configuration
- **App_WebReferences/** - Web service references
- **ConfigFiles/** - Configuration JSON files
- **Content/** - Web fonts and CSS
- **GenHandlers/** - HTTP handlers for AJAX/API calls
- **Helpers/** - Page and control helpers
- **images/** - Static image assets
- **js/** - JavaScript files
- **My Project/** - VB.NET project settings
- **Properties/** - Assembly information
- **Reports/** - Print-friendly report pages
- **Scripts/** - Third-party scripts
- **Src/** - Angular/modern JS source
- **styles/** - CSS themes and styles
- **User Controls/** - Reusable ASP.NET user controls
- **Root Files** - ASPX pages and configuration files

### Detailed Structure

```
IFM.VR.Web/
├── App_Start/
│   └── ServicesConfig.vb
│
├── App_WebReferences/
│   └── CRS/
│       ├── ComparativeRatingService.disco
│       ├── ComparativeRatingService.discomap
│       ├── ComparativeRatingService.wsdl
│       └── ComparativeRatingService[0-1].xsd
│
├── ConfigFIles/
│   ├── DFR_UWQuestions.json
│   └── PPA_UWQuestions.json
│
├── Content/
│   ├── webfonts/
│   │   ├── apCustomFont.[eot|svg|ttf|woff|woff2]
│   │   ├── fa-brands-400.[eot|svg|ttf|woff|woff2]
│   │   ├── fa-regular-400.[eot|svg|ttf|woff|woff2]
│   │   └── fa-solid-900.[eot|svg|ttf|woff|woff2]
│   ├── brands.css / brands.min.css
│   ├── fontawesome.css / fontawesome.min.css
│   └── solid.css / solid.min.css
│
├── GenHandlers/
│   ├── VR_Comm/ (Commercial Handlers)
│   │   ├── CPPCrimeClassCodeLookup.ashx[.vb]
│   │   ├── CPRBuildingClassCodeLookup.ashx[.vb]
│   │   ├── CPREQClassificationLookup.ashx[.vb]
│   │   ├── NaicsCodeLookup.ashx[.vb]
│   │   ├── PIOClassCodeLookup.ashx[.vb]
│   │   ├── RACAHandler.ashx[.vb]
│   │   ├── ReverseVehicleClassCodeLookup.ashx[.vb]
│   │   ├── VehicleClassCodeLookup.ashx[.vb]
│   │   ├── VinHandlerCAP.ashx[.vb]
│   │   └── WCPClassCodeSearch.ashx[.vb]
│   │
│   ├── VR_Pers/ (Personal Lines Handlers)
│   │   ├── AdditionalInterestLookup.ashx[.vb]
│   │   ├── ApplicantLookup.ashx[.vb]
│   │   ├── BankNameLookup.ashx[.vb]
│   │   ├── BopBuildingClassification.ashx[.vb]
│   │   ├── CityCountyLookup.ashx[.vb]
│   │   ├── ClientNameAutoComplete.ashx[.vb]
│   │   ├── CommRiskGrades.ashx[.vb]
│   │   ├── GetCommClassCodes.ashx[.vb]
│   │   ├── GetMineSubsidenceByState.ashx[.vb]
│   │   ├── GetQuoteAsJSON.ashx[.vb]
│   │   ├── GetQuoteAsXML.ashx[.vb]
│   │   ├── GetTownshipsForCountyName.ashx[.vb]
│   │   ├── MakeListHandler.ashx[.vb]
│   │   ├── MakeModelLookup.ashx[.vb]
│   │   ├── ModelListHandler.ashx[.vb]
│   │   ├── ProtectionClassLookup.ashx[.vb]
│   │   ├── QuoteAttachmentManager.ashx[.vb]
│   │   ├── QuoteLookup.ashx[.vb]
│   │   ├── QuoteStats.ashx[.vb]
│   │   ├── UWHandler.ashx[.vb]
│   │   ├── VinHandler.ashx[.vb]
│   │   └── VRGenericHandlerBase.ashx[.vb]
│   │
│   └── UWHandler.ashx[.vb]
│
├── Helpers/
│   ├── AddressOtherField.vb
│   ├── AddressOtherFieldPrefixHelper.vb
│   ├── BaseMasterPage.vb
│   ├── BasePage.vb
│   ├── ControlValidationHelper.vb
│   ├── EffectiveDateHelper.vb
│   ├── Endorsement_ChangeBtnEnable.vb
│   ├── EndorsementsCppHelper.vb
│   ├── EndorsementsPreexistingHelper.vb
│   ├── EndorsementsRemarksHelper.vb
│   ├── EndorsementStructures.vb
│   ├── ENUMHelper.vb
│   ├── FindAppliedAdditionalInterestList.vb
│   ├── IntegrationHelper.vb
│   ├── modCommon.vb
│   ├── MultistateHelper.vb
│   ├── NewCo_Prefill_Helper.vb
│   ├── PrintFriendlyExpireNoticeHelper.vb
│   ├── RemoveRccBillingPayPlan.vb
│   ├── RequestRate.vb
│   ├── SummaryHelperClass.vb
│   ├── UmbrellaHelper.vb
│   ├── VRWebExtensions.vb
│   └── WebHelper_Personal.vb
│
├── images/
│   ├── test/ (Development images)
│   └── (Numerous UI images, icons, logos)
│
├── js/
│   ├── 3rdParty/
│   │   ├── bowser.min.js
│   │   ├── Chart.min.js
│   │   ├── jquery-2.1.0-vsdoc.js
│   │   ├── jquery.browser.js
│   │   ├── jquery.cookie.js
│   │   ├── jquery.dirtyFields.js
│   │   ├── jquery.mask.js
│   │   ├── jquery.watermark.js
│   │   ├── menubar.js
│   │   ├── modernizr-2.6.2.js
│   │   ├── qunit-1.20.0.js
│   │   ├── snowstorm-min.js
│   │   └── VrSplitButton.js
│   │
│   ├── unitTests/
│   │   └── jsIFMVR.js
│   │
│   └── (Application JavaScript files)
│       ├── BOPBuilding.js
│       ├── qSearch.js
│       ├── QuoteSearchResults.js
│       ├── treeview.js
│       ├── vr.core.js
│       ├── VR3Stats.js
│       ├── VR_ctl_App_Rate.js
│       ├── VrAdditionalInterestSearch.js
│       ├── VrAllLines.js
│       ├── VrApp.js
│       ├── VrApplicantSearch.js
│       ├── VrArrays.js
│       ├── VrAutoLine.js
│       ├── vrBOP.js
│       ├── vrCAP.js
│       ├── vrCGL.js
│       ├── VRClassCodes.js
│       ├── vrCPP.js
│       ├── vrCPR.js
│       ├── VRDataFetcher.js
│       ├── VrDate.js
│       ├── VrDwellingFireLine.js
│       ├── VrFarmLine.js
│       ├── VrFarmUWQuestions.js
│       ├── VrFileUpload.js
│       ├── VrGlClassCodes.js
│       ├── VrHomeLine.js
│       ├── VrMiniClientSearch.js
│       ├── VrPersonal.js
│       ├── VrProtectionClassLookup.js
│       ├── VRQuoteSummaryActions.js
│       ├── VrRiskGrade.js
│       └── vrWCP.js
│
├── My Project/
│   ├── MyExtensions/
│   │   └── MyWebExtension.vb
│   ├── Application.Designer.vb
│   ├── Application.myapp
│   ├── AssemblyInfo.vb
│   ├── Resources.Designer.vb
│   ├── Resources.resx
│   ├── Settings.Designer.vb
│   └── Settings.settings
│
├── Properties/
│   ├── AssemblyInfo.cs
│   ├── AssemblyInfo.tt
│   └── AssemblyInfo1.cs
│
├── Reports/ (Print-Friendly Reports)
│   ├── CAP/
│   │   ├── ctl_PF_VehicleData.ascx[.designer.vb|.vb]
│   │   └── VehicleData.aspx[.designer.vb|.vb]
│   │
│   ├── DFR/
│   │   └── PFQuoteSummary_DFR.aspx[.designer.vb|.vb]
│   │
│   ├── FAR/
│   │   ├── ctlBarnsBuildings.ascx[.designer.vb|.vb]
│   │   ├── ctlBarnsBuildingsList.ascx[.designer.vb|.vb]
│   │   ├── ctlDwelling.ascx[.designer.vb|.vb]
│   │   ├── ctlDwellingList.ascx[.designer.vb|.vb]
│   │   ├── ctlFarmIncidentalLimits.ascx[.designer.vb|.vb]
│   │   ├── ctlOtherCoverages.ascx[.designer.vb|.vb]
│   │   ├── ctlPageBreak.ascx[.designer.vb|.vb]
│   │   ├── ctlPeakSeasons.ascx[.designer.vb|.vb]
│   │   ├── ctlPersonalProperty.ascx[.designer.vb|.vb]
│   │   ├── ctlPersonalPropertyList.ascx[.designer.vb|.vb]
│   │   └── PFQuoteSummary_FAR.aspx[.designer.vb|.vb]
│   │
│   ├── HOM/
│   │   └── PFQuoteSummary_HOM.aspx[.designer.vb|.vb]
│   │
│   ├── PPA/
│   │   ├── wkhtmltopdf/ (PDF generation libraries)
│   │   ├── PFQuoteSummary.aspx[.designer.vb|.vb]
│   │   ├── VR3Proposal_ClientAndAgencyInfo.ascx[.designer.vb|.vb]
│   │   ├── VR3Proposal_Disclaimer.ascx[.designer.vb|.vb]
│   │   ├── VR3Proposal_PaymentOptions.ascx[.designer.vb|.vb]
│   │   ├── VR3QuoteSummaryLoader.aspx[.designer.vb|.vb]
│   │   ├── VR3QuoteSummaryVehicle.ascx[.designer.vb|.vb]
│   │   └── VR3QuoteSummaryVehicleList.ascx[.designer.vb|.vb]
│   │
│   ├── wkhtmltopdf/ (Shared PDF libraries)
│   │
│   └── (Common report controls)
│       ├── ctlClientAndAgencyInfo.ascx[.designer.vb|.vb]
│       ├── ctlDisclaimer.ascx[.designer.vb|.vb]
│       ├── ctlPaymentOptions.ascx[.designer.vb|.vb]
│       ├── ctlPFFooter.ascx[.designer.vb|.vb]
│       └── ctlPFHeader.ascx[.designer.vb|.vb]
│
├── Scripts/
│   ├── Chart.js
│   └── Chart.min.js
│
├── Src/ (Modern JavaScript Source)
│   ├── MyVr/
│   │   └── controls/
│   │       ├── Endorsements/
│   │       │   ├── EndorsementMaster.html
│   │       │   ├── EndorsementMasterController.js
│   │       │   ├── EndorsementSearcher.html
│   │       │   ├── EndorsementSearcherController.js
│   │       │   ├── EndorsementSearchResult.html
│   │       │   └── EndorsementSearchResultController.js
│   │       ├── Home/
│   │       │   ├── Home.html
│   │       │   └── Home.js
│   │       └── Quote/
│   │           ├── QuoteSearch.html
│   │           └── QuoteSearchController.js
│   └── Routes.js
│
├── styles/ (CSS Theme System)
│   ├── changes/
│   ├── corpBilling/
│   ├── corpEndorsement/
│   ├── corpReadOnly/
│   ├── corpSearchResults/
│   ├── cupertino/
│   ├── darkhive/
│   ├── darkness/
│   ├── flick/
│   ├── green/
│   ├── orange/
│   ├── orange_shine/
│   ├── overcast/
│   ├── pepper/
│   ├── redmond/
│   ├── smoothness/
│   ├── stpatty/
│   └── vader/
│   (Each contains images/ and jquery-ui.css)
│   └── (Root style files)
│       ├── bootstrap_Mods.css
│       ├── common.css
│       ├── jqueryUiMenuBar.css
│       ├── normalize.css
│       ├── qunit-1.20.0.css
│       ├── quoteMenu.css
│       ├── site.css
│       ├── TreeView.css
│       └── vr.css
│
├── User Controls/ (Extensive ASP.NET User Controls)
│   ├── Application/
│   │   ├── CGL/
│   │   │   ├── ctl_AppSection_CGL.ascx[.designer.vb|.vb]
│   │   │   └── ctl_WorkflowManager_App_CGL.ascx[.designer.vb|.vb]
│   │   │
│   │   ├── DFR/
│   │   │   ├── ctl_DFR_AppSection.ascx[.designer.vb|.vb]
│   │   │   └── ctl_WorkFlowManager_DFR_App.ascx[.designer.vb|.vb]
│   │   │
│   │   ├── FAR/
│   │   │   ├── AppSection/
│   │   │   │   ├── Locations/
│   │   │   │   │   ├── ctl_Farm_Location_App.ascx[.designer.vb|.vb]
│   │   │   │   │   ├── ctl_Farm_Location_Description.ascx[.designer.vb|.vb]
│   │   │   │   │   ├── ctl_Farm_Location_Description_List.ascx[.designer.vb|.vb]
│   │   │   │   │   ├── ctl_Farm_LocationsList_App.ascx[.designer.vb|.vb]
│   │   │   │   │   └── ctl_Farm_Structures_App.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_Farm_Remarks.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_FarmPolicyCoverage_AppSide.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_PolicyholderFarm_AppSide.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctlFamilyMedicalPayments_App.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctlResidentName_App.ascx[.designer.vb|.vb]
│   │   │   │   └── ctlResidentName_Commercial_App.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_AppSection_Farm.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_WorkflowManager_App_Far.ascx[.designer.vb|.vb]
│   │   │   └── ctlUWQuestionsFARM.ascx[.designer.vb|.vb]
│   │   │
│   │   ├── FUPPUP/ (Farm/Umbrella/Personal Package)
│   │   │   ├── ctl_AppSection_fuppup.ascx[.designer.vb|.vb]
│   │   │   └── ctl_WorkflowManager_App_fuppup.ascx[.designer.vb|.vb]
│   │   │
│   │   ├── HOM/
│   │   │   ├── ctl_CoverageAddress_HOM_App_Item.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Coverages_HOM_App.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Coverages_HOM_App_Item.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Coverages_HOM_App_Section.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_CoveragesAdditionalInterests_HOM_App.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_CoveragesAdditionalInterestsList_HOM_App.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_HOM_App_Section.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_InlandMarine_HOM_App.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Master_HOM_APP.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_PropertyUpdates_HOM_App.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_RVwatercraft_HOM_App.ascx[.designer.vb|.vb]
│   │   │   └── ctl_RVwatercraft_Hom_App_Item.ascx[.designer.vb|.vb]
│   │   │
│   │   ├── PPA/
│   │   │   ├── ctl_AdditionalInterest_MiniSerach.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_App_Master_Edit.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_App_Section.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Billing_Info_PPA.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Driver_App.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_DriverList_App.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Employment_Info_PPA.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_LossViolations_App.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Prior_Carrier_PPA.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Vehicle_App.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_VehicleList_App.ascx[.designer.vb|.vb]
│   │   │   ├── ctlCoverage_PPA_ScheduledItem.ascx[.designer.vb|.vb]
│   │   │   ├── ctlCoverage_PPA_ScheduledItemsList.ascx[.designer.vb|.vb]
│   │   │   ├── ctlRecentlyManufacturedVehicle_APP.ascx[.designer.vb|.vb]
│   │   │   ├── ctlUWQuestions_PPA.ascx[.designer.vb|.vb]
│   │   │   ├── ctlVehicleAdditionalInterest.ascx[.designer.vb|.vb]
│   │   │   └── ctlVehicleAdditionalInterestList.ascx[.designer.vb|.vb]
│   │   │
│   │   └── (Common Application Controls)
│   │       ├── ctl_App_Rate.ascx[.designer.vb|.vb]
│   │       ├── ctl_AppPolicyholder.ascx[.designer.vb|.vb]
│   │       ├── ctl_AttachmentUpload.ascx[.designer.vb|.vb]
│   │       ├── ctl_Esignature.ascx[.designer.vb|.vb]
│   │       ├── ctl_OrderClueAndOrMVR.ascx[.designer.vb|.vb]
│   │       ├── ctl_Producer.ascx[.designer.vb|.vb]
│   │       ├── ctl_ReturnToQuoteSide.ascx[.designer.vb|.vb]
│   │       ├── ctl_RouteToUw.ascx[.designer.vb|.vb]
│   │       ├── ctl_UnderwritingQuestionsByLob.ascx[.designer.vb|.vb]
│   │       └── ctlUWQuestions.ascx[.designer.vb|.vb]
│   │
│   ├── Configuration/
│   │   └── PPA/
│   │       ├── ctlDefaultCoverageList.ascx[.designer.vb|.vb]
│   │       ├── ctlDefaultCoverageRowHeaders.ascx[.designer.vb|.vb]
│   │       ├── ctlDefaultCoverages.ascx[.designer.vb|.vb]
│   │       ├── ctlDefaultUserCoverages.ascx[.designer.vb|.vb]
│   │       └── UserCoverageDefaults.aspx[.designer.vb|.vb]
│   │
│   ├── Endorsements/
│   │   ├── Application/
│   │   │   ├── BOP/
│   │   │   │   ├── Locations/
│   │   │   │   │   ├── Buildings/ (7 controls)
│   │   │   │   │   └── (4 location controls)
│   │   │   │   ├── PolicyLevelCoverages/ (3 controls)
│   │   │   │   └── ctl_WorkflowManager_BOP_ENDO.ascx[.designer.vb|.vb]
│   │   │   │
│   │   │   └── CPP/
│   │   │       ├── ClassCode/ (2 controls)
│   │   │       ├── Locations/
│   │   │       │   ├── Buildings/ (2 controls)
│   │   │       │   └── (9 location controls)
│   │   │       ├── ctl_CPP_ENDO_App_InlandMarine.ascx[.designer.vb|.vb]
│   │   │       ├── ctl_CPP_ENDO_InlandMarine.ascx[.designer.vb|.vb]
│   │   │       ├── ctl_InlandMarineAssignedAI.ascx[.designer.vb|.vb]
│   │   │       ├── ctl_InlandMarineAssignedAIList.ascx[.designer.vb|.vb]
│   │   │       └── ctl_WorkflowManager_CPP_ENDO.ascx[.designer.vb|.vb]
│   │   │
│   │   ├── Billing/
│   │   │   ├── billingAccountSummary.ascx[.designer.vb|.vb]
│   │   │   ├── billingFutureInfo.ascx[.designer.vb|.vb]
│   │   │   ├── billingInformation.ascx[.designer.vb|.vb]
│   │   │   ├── billingStatementInfo.ascx[.designer.vb|.vb]
│   │   │   └── billingTransactionHistory.ascx[.designer.vb|.vb]
│   │   │
│   │   ├── CommonControls/
│   │   │   ├── ctl_ENDO_App_PhotographersEquipment.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Endo_CTEQ.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Endo_CTEQList.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Endo_VehicleAdditionalInterest.ascx[.designer.vb|.vb]
│   │   │   └── ctl_Endo_VehicleAdditionalInterestList.ascx[.designer.vb|.vb]
│   │   │
│   │   └── (Root Endorsement Controls)
│   │       ├── ctl_WorkflowManager_Billing_Update.ascx[.designer.vb|.vb]
│   │       ├── ctlBillingChangeSummary.ascx[.designer.vb|.vb]
│   │       ├── ctlBillingInfo.ascx[.designer.vb|.vb]
│   │       ├── ctlEndorsementRemoveVehicle.ascx[.designer.vb|.vb]
│   │       ├── ctlEndorsementReplaceVehicle.ascx[.designer.vb|.vb]
│   │       ├── ctlPolicyHistory.ascx[.designer.vb|.vb]
│   │       ├── ctlPolicyInfo.ascx[.designer.vb|.vb]
│   │       ├── ctlPrintHistory.ascx[.designer.vb|.vb]
│   │       └── ctlRecentManufacturedVehicle.ascx[.designer.vb|.vb]
│   │
│   ├── InlandMarine/
│   │   ├── ctlInlandMarine.ascx[.designer.vb|.vb]
│   │   ├── ctlInlandMarineIncreasedLimit.ascx[.designer.vb|.vb]
│   │   └── ctlInlandMarineIncreasedLimitList.ascx[.designer.vb|.vb]
│   │
│   ├── MyVelocirater/
│   │   ├── ctlQuoteSearch.ascx[.designer.vb|.vb]
│   │   ├── ctlQuoteSearchaJax.ascx[.designer.vb|.vb]
│   │   ├── ctlQuoteSearchResults.ascx[.designer.vb|.vb]
│   │   └── ctlVr3Stats.ascx[.designer.vb|.vb]
│   │
│   ├── QuoteEdit/
│   │   ├── CGL/
│   │   │   ├── ClassCode/ (2 controls)
│   │   │   ├── Locations/ (3 controls)
│   │   │   ├── PolicyLevelCoverages/ (3 controls)
│   │   │   ├── ctl_Summary_CGL.ascx[.designer.vb|.vb]
│   │   │   └── ctl_WorkflowManager_CGL_Quote.ascx[.designer.vb|.vb]
│   │   │
│   │   ├── DFR/
│   │   │   ├── Residence/ (2 controls)
│   │   │   ├── ctl_WorkFlowManager_DFR_Quote.ascx[.designer.vb|.vb]
│   │   │   └── ctlQuoteSummary_DFR.ascx[.designer.vb|.vb]
│   │   │
│   │   ├── FAR/
│   │   │   ├── CoverageControls/ (4 controls)
│   │   │   ├── FarmBuildingControls/ (5 controls)
│   │   │   ├── LocationControls/ (3 controls)
│   │   │   ├── PersonalPropertyControls/ (18 controls)
│   │   │   ├── ctl_Farm_Basic_Policy_Info.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Insured_Applicant_Manager.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_WorkflowManager_Quote_Farm.ascx[.designer.vb|.vb]
│   │   │   ├── ctlFarmInlandMarine.ascx[.designer.vb|.vb]
│   │   │   ├── ctlFarmLocation.ascx[.designer.vb|.vb]
│   │   │   ├── ctlFarmLocationCoverage.ascx[.designer.vb|.vb]
│   │   │   ├── ctlFarmLocationList.ascx[.designer.vb|.vb]
│   │   │   ├── ctlFarmPersonalProperty.ascx[.designer.vb|.vb]
│   │   │   ├── ctlFarmPolicyCoverages.ascx[.designer.vb|.vb]
│   │   │   ├── ctlIMRVWater.ascx[.designer.vb|.vb]
│   │   │   ├── ctlInlandMarineItem.ascx[.designer.vb|.vb]
│   │   │   ├── ctlIRPM.ascx[.designer.vb|.vb]
│   │   │   └── ctlQuoteSummary_Farm.ascx[.designer.vb|.vb]
│   │   │
│   │   ├── FUPPUP/
│   │   │   ├── FamFarmCorpControls/ (2 controls)
│   │   │   ├── SummaryControls/ (4 controls + 2 VB classes)
│   │   │   ├── ctl_FUPPUP_CoverageLimits.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_FUPPUP_MiscPolicyInfo.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_FUPPUP_PFSummary.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_FUPPUP_QuoteSummary.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_FUPPUP_UnderlyingPolicies.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_FUPPUP_UnderlyingPolicy_Item.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_WorkflowManager_Quote_fuppup.ascx[.designer.vb|.vb]
│   │   │   └── ctlUmbrellaPolicyCoverages.ascx[.designer.vb|.vb]
│   │   │
│   │   ├── HOM/
│   │   │   ├── Property/ (6 controls)
│   │   │   ├── SectionCoverages/
│   │   │   │   ├── HomSectionCoverageControls/ (20+ controls)
│   │   │   │   ├── ctlHomSectionCoverages.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctlSectionCoverageControlBase.ascx[.designer.vb|.vb]
│   │   │   │   └── ctlSectionCoverageItem.ascx[.designer.vb|.vb]
│   │   │   ├── ctlHomeCoverages.ascx[.designer.vb|.vb]
│   │   │   ├── ctlHomePersonalLossItem.ascx[.designer.vb|.vb]
│   │   │   ├── ctlHomePersonalLossList.ascx[.designer.vb|.vb]
│   │   │   ├── ctlHomeQuote.ascx[.designer.vb|.vb]
│   │   │   ├── ctlInlandMarineItem.ascx[.designer.vb|.vb]
│   │   │   ├── ctlInlandMarineList.ascx[.designer.vb|.vb]
│   │   │   ├── ctlQuoteSummary_HOM.ascx[.designer.vb|.vb]
│   │   │   ├── ctlRVWatercraftMotorItem.ascx[.designer.vb|.vb]
│   │   │   ├── ctlRVWatercraftOperatorItem.ascx[.designer.vb|.vb]
│   │   │   ├── ctlRVWItem.ascx[.designer.vb|.vb]
│   │   │   └── ctlRVWList.ascx[.designer.vb|.vb]
│   │   │
│   │   ├── PPA/
│   │   │   ├── ctl_Master_Edit.ascx[.designer.vb|.vb]
│   │   │   ├── ctlAccidentHistoryItem.ascx[.designer.vb|.vb]
│   │   │   ├── ctlAccidentHistoryList.ascx[.designer.vb|.vb]
│   │   │   ├── ctlCoverage_PPA.ascx[.designer.vb|.vb]
│   │   │   ├── ctlCoverage_PPA_Vehicle_List.ascx[.designer.vb|.vb]
│   │   │   ├── ctlCoverage_PPA_VehicleSpecific.ascx[.designer.vb|.vb]
│   │   │   ├── ctlDriver_PPA.ascx[.designer.vb|.vb]
│   │   │   ├── ctlDriverList.ascx[.designer.vb|.vb]
│   │   │   ├── ctlLossHistoryGeneric.ascx[.designer.vb|.vb]
│   │   │   ├── ctlPayPlanOptions.ascx[.designer.vb|.vb]
│   │   │   ├── ctlPrefill_PPA.ascx[.designer.vb|.vb]
│   │   │   ├── ctlQsummary_PPA.ascx[.designer.vb|.vb]
│   │   │   ├── ctlQsummary_PPA_Vehicle.ascx[.designer.vb|.vb]
│   │   │   ├── ctlQsummary_PPA_Vehicle_List.ascx[.designer.vb|.vb]
│   │   │   ├── ctlVehicle_PPA.ascx[.designer.vb|.vb]
│   │   │   ├── ctlVehicleList.ascx[.designer.vb|.vb]
│   │   │   ├── ctlVinLookup.ascx[.designer.vb|.vb]
│   │   │   ├── ctlViolationItem.ascx[.designer.vb|.vb]
│   │   │   └── ctlViolationList.ascx[.designer.vb|.vb]
│   │   │
│   │   └── (Common Quote Edit Controls)
│   │       ├── ctl_Personal_NewQuoteForClient.ascx[.designer.vb|.vb]
│   │       ├── ctlApplicant.ascx[.designer.vb|.vb]
│   │       ├── ctlApplicantList.ascx[.designer.vb|.vb]
│   │       ├── ctlDisplayDiamondRatingErrors.ascx[.designer.vb|.vb]
│   │       ├── ctlIMRVWatercraft.ascx[.designer.vb|.vb]
│   │       ├── ctlInsured.ascx[.designer.vb|.vb]
│   │       ├── ctlIsuredList.ascx[.designer.vb|.vb]
│   │       ├── ctlMiniClientSearch.ascx[.designer.vb|.vb]
│   │       ├── ctlQuoteSummaryActions.ascx[.designer.vb|.vb]
│   │       └── ctlRiskGradeSearch.ascx[.designer.vb|.vb]
│   │
│   ├── RV-Watercrafts/
│   │   ├── ctlRV_Watercraft.ascx[.designer.vb|.vb]
│   │   ├── ctlRV_WatercraftList.ascx[.designer.vb|.vb]
│   │   ├── ctlYoungestOperator.ascx[.designer.vb|.vb]
│   │   ├── WaterCraftOperatorItem.ascx[.designer.vb|.vb]
│   │   └── WaterCraftOperators.ascx[.designer.vb|.vb]
│   │
│   ├── VR Commercial/
│   │   ├── Application/
│   │   │   ├── BOP/
│   │   │   │   ├── ClassCode/ (2 controls)
│   │   │   │   ├── ctl_AppSection_BOP.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_BOP_App_AdditionalServices.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_BOP_App_Building.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_BOP_App_BuildingList.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_BOP_App_Location.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_BOP_App_LocationList.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_WorkflowManager_App_BOP.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctlCommercialUWQuestionItem.ascx[.designer.vb|.vb]
│   │   │   │   └── ctlCommercialUWQuestionList.ascx[.designer.vb|.vb]
│   │   │   │
│   │   │   ├── CAP/
│   │   │   │   ├── ctl_AppSection_CAP.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_CAP_App_Vehicle.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_CAP_App_Vehiclelist.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_CAP_Driver.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_CAP_DriverList.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_CAP_Symbols.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_vehicle_item.ascx[.designer.vb|.vb]
│   │   │   │   └── ctl_WorkflowMgr_App_CAP.ascx[.designer.vb|.vb]
│   │   │   │
│   │   │   ├── CGL/
│   │   │   │   ├── ctl_App_AdditionalInsureds_CGL.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_AppSection_CGL.ascx[.designer.vb|.vb]
│   │   │   │   └── ctl_WorkflowManager_App_CGL.ascx[.designer.vb|.vb]
│   │   │   │
│   │   │   ├── CPP/
│   │   │   │   ├── ctl_App_AdditionalInsureds_CPP.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_AppSection_CPP.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_CPP_App_Building.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_CPP_App_BuildingList.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_CPP_App_InlandMarine.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_CPP_App_Location.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_CPP_App_LocationList.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_WorkflowManager_App_CPP.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctlCommercialUWQuestionItem_CPP.ascx[.designer.vb|.vb]
│   │   │   │   └── ctlCommercialUWQuestionList_CPP.ascx[.designer.vb|.vb]
│   │   │   │
│   │   │   ├── CPR/
│   │   │   │   ├── ctl_App_AdditionalInsureds_CPR.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_AppSection_CPR.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_CPR_App_Building.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_CPR_App_BuildingList.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_CPR_App_Location.ascx[.designer.vb|.vb]
│   │   │   │   ├── ctl_CPR_App_LocationList.ascx[.designer.vb|.vb]
│   │   │   │   └── ctl_WorkflowManager_App_CPR.ascx[.designer.vb|.vb]
│   │   │   │
│   │   │   └── WCP/
│   │   │       ├── ctl_AppSection_WCP.ascx[.designer.vb|.vb]
│   │   │       ├── ctl_WCP_NamedIndividual.ascx[.designer.vb|.vb]
│   │   │       ├── ctl_WCP_Workplace.ascx[.designer.vb|.vb]
│   │   │       └── ctl_WorkflowMgr_App_WCP.ascx[.designer.vb|.vb]
│   │   │
│   │   ├── Common/
│   │   │   ├── DocumentPrinting/
│   │   │   │   └── ctlCommercial_DocPrint.ascx[.designer.vb|.vb]
│   │   │   ├── IRPM/
│   │   │   │   └── ctlCommercial_IRPM.ascx[.designer.vb|.vb]
│   │   │   ├── IRPM_CPP/
│   │   │   │   └── ctlCommercial_IRPM_CPP.ascx[.designer.vb|.vb]
│   │   │   ├── PF_ScheduledConstEquipment/
│   │   │   │   └── ctl_PF_ScheduledConstEquipment.ascx[.designer.vb|.vb]
│   │   │   ├── PF_VehicleDataReport/
│   │   │   │   └── ctl_PF_VehicleData.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_App_AdditionalInsureds.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_App_AdditionalInterest.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_App_AdditionalInterestList.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_App_AdditionalPolicyholder.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_App_AdditionalPolicyholderList.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_App_AddlInsd.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_App_ContractorsScheduledEquipmentItem.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_App_ContractorsScheduledEquipmentList.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_App_CTEQ.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_App_CTEQList.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_App_GeneralRemarks.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_App_PhotographersEquipment.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Comm_Classifications.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Comm_ClassificationsList.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Comm_EmailUW.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Comm_NewQuoteForClient.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Location_displayAddress.ascx[.designer.vb|.vb]
│   │   │   ├── ctl_Locations_displayAddressList.ascx[.designer.vb|.vb]
│   │   │   └── ctlCommercialDataPrefillEntry.ascx[.designer.vb|.vb]
│   │   │
│   │   └── Quote/
│   │       ├── BOP/
│   │       │   ├── Locations/
│   │       │   │   ├── Buildings/ (5 controls)
│   │       │   │   └── (3 location controls)
│   │       │   ├── PolicyLevelCoverages/ (3 controls)
│   │       │   ├── ctl_BOP_PFSummary.ascx[.designer.vb|.vb]
│   │       │   ├── ctl_BOP_QuoteSummary.ascx[.designer.vb|.vb]
│   │       │   └── ctl_WorkflowManager_BOP_Quote.ascx[.designer.vb|.vb]
│   │       │
│   │       ├── CAP/
│   │       │   ├── ctl_CAP_Coverages.ascx[.designer.vb|.vb]
│   │       │   ├── ctl_CAP_PFSummary.ascx[.designer.vb|.vb]
│   │       │   ├── ctl_CAP_QuoteSummary.ascx[.designer.vb|.vb]
│   │       │   ├── ctl_CAP_Vehicle.ascx[.designer.vb|.vb]
│   │       │   ├── ctl_CAP_VehicleList.ascx[.designer.vb|.vb]
│   │       │   └── ctl_WorkflowMgr_Quote_CAP.ascx[.designer.vb|.vb]
│   │       │
│   │       ├── CGL/
│   │       │   ├── ClassCode/ (2 controls)
│   │       │   ├── Locations/ (3 controls)
│   │       │   ├── PolicyLevelCoverages/ (3 controls)
│   │       │   ├── ctl_CGL_PFSummary.ascx[.designer.vb|.vb]
│   │       │   ├── ctl_CGL_QuoteSummary.ascx[.designer.vb|.vb]
│   │       │   └── ctl_WorkflowManager_Quote_CGL.ascx[.designer.vb|.vb]
│   │       │
│   │       ├── CPP/
│   │       │   ├── ClassCode/ (1 control)
│   │       │   ├── CoverageControls/ (18 inland marine controls)
│   │       │   ├── Locations/
│   │       │   │   ├── Buildings/ (2 controls)
│   │       │   │   └── (8 location controls)
│   │       │   ├── PolicyCoverages/ (2 controls)
│   │       │   ├── ctl_CPP_Crime.ascx[.designer.vb|.vb]
│   │       │   ├── ctl_CPP_InlandMarine.ascx[.designer.vb|.vb]
│   │       │   ├── ctl_CPP_PFSummary.ascx[.designer.vb|.vb]
│   │       │   ├── ctl_CPP_QuoteSummary.ascx[.designer.vb|.vb]
│   │       │   └── ctl_WorkflowManager_Quote_CPP.ascx[.designer.vb|.vb]
│   │       │
│   │       ├── CPR/
│   │       │   ├── ClassCode/ (3 controls)
│   │       │   ├── Locations/
│   │       │   │   ├── Buildings/ (2 controls)
│   │       │   │   └── (7 location controls)
│   │       │   ├── PolicyLevelCoverages/ (3 controls)
│   │       │   ├── ctl_CPR_PFSummary.ascx[.designer.vb|.vb]
│   │       │   ├── ctl_CPR_QuoteSummary.ascx[.designer.vb|.vb]
│   │       │   └── ctl_WorkflowManager_Quote_CPR.ascx[.designer.vb|.vb]
│   │       │
│   │       ├── WCP/
│   │       │   ├── ctl_WCP_Classification.ascx[.designer.vb|.vb]
│   │       │   ├── ctl_WCP_Coverages.ascx[.designer.vb|.vb]
│   │       │   ├── ctl_WCP_Location.ascx[.designer.vb|.vb]
│   │       │   ├── ctl_WCP_LocationList.ascx[.designer.vb|.vb]
│   │       │   ├── ctl_WCP_PFSummary.ascx[.designer.vb|.vb]
│   │       │   ├── ctl_WCP_QuoteSummary.ascx[.designer.vb|.vb]
│   │       │   └── ctl_WorkflowMgr_Quote_WCP.ascx[.designer.vb|.vb]
│   │       │
│   │       └── PolicyDiscounts.ascx[.designer.vb|.vb]
│   │
│   └── (Root User Control Files)
│       ├── ctlEffectiveDateChecker.ascx[.designer.vb|.vb]
│       ├── ctlPageStartupScript.ascx[.designer.vb|.vb]
│       ├── ctlProposalSelection.ascx[.designer.vb|.vb]
│       ├── ctlTreeView.ascx[.designer.vb|.vb]
│       ├── ctlUWQuestionsPopup.ascx[.designer.vb|.vb]
│       ├── ctlValidationSummary.ascx[.designer.vb|.vb]
│       ├── ctlWarnSessionExpiring.ascx[.designer.vb|.vb]
│       ├── VRControlBase.ascx[.designer.vb|.vb]
│       ├── VrControlBaseEssentials.ascx[.designer.vb|.vb]
│       ├── VRMasterControlBase.ascx[.designer.vb|.vb]
│       └── VRTest_UW.aspx[.vb]
│
├── (Root Web Application Files)
│   ├── CopyVrQuotes.aspx[.designer.vb|.vb]
│   ├── Deployment Notes.txt
│   ├── diaAppSettings.config
│   ├── DiamondStaticData.xml
│   ├── DiamondStaticData_Overrides_Company2.xml
│   ├── DiamondStaticData_Overrides_IL.xml
│   ├── DiamondStaticData_Overrides_IL_Company2.xml
│   ├── DiamondStaticData_Overrides_IN.xml
│   ├── DiamondStaticData_Overrides_IN_Company2.xml
│   ├── DiamondStaticData_Overrides_KY.xml
│   ├── DiamondStaticData_Overrides_KY_Company2.xml
│   ├── DiamondStaticData_Overrides_OH.xml
│   ├── DiamondStaticData_Overrides_OH_Company2.xml
│   ├── diaServiceModelBehaviors.config
│   ├── diaServiceModelBindings.config
│   ├── diaServiceModelClient.config
│   ├── diaServiceModelExtensions.config
│   ├── EnterpriseLibraryConfiguration.config
│   ├── favicon_VR.ico
│   ├── Global.asax[.vb]
│   ├── IFM.VR.Web.vbproj
│   ├── jsUnitTestPage.aspx[.designer.vb|.vb]
│   ├── MyVelocirater.aspx[.designer.vb|.vb]
│   ├── MyVelocirater2.aspx[.designer.vb|.vb]
│   ├── MyVR.aspx[.designer.vb|.vb]
│   ├── MyVr.Master[.designer.vb|.vb]
│   ├── packages.config
│   ├── PF_ContractorEquipment.aspx[.designer.vb|.vb]
│   ├── ServiceProvider.vb
│   ├── test.vb
│   ├── testpopup.aspx[.designer.vb|.vb]
│   ├── VehicleData.aspx[.designer.vb|.vb]
│   ├── VelociRater.Master[.designer.vb|.vb]
│   │
│   ├── (Line of Business Pages)
│   │   ├── VR3360ValueReturn.aspx[.designer.vb|.vb]
│   │   ├── VR3Auto.aspx[.designer.vb|.vb]
│   │   ├── VR3Auto_UserDefaultCoverages.aspx[.designer.vb|.vb]
│   │   ├── VR3AutoApp.aspx[.designer.vb|.vb]
│   │   ├── VR3Bop.aspx[.designer.vb|.vb]
│   │   ├── VR3BopApp.aspx[.designer.vb|.vb]
│   │   ├── VR3CAPApp.aspx[.designer.vb|.vb]
│   │   ├── VR3CAPQuote.aspx[.designer.vb|.vb]
│   │   ├── VR3Cgl.aspx[.designer.vb|.vb]
│   │   ├── VR3CglApp.aspx[.designer.vb|.vb]
│   │   ├── VR3Cpp.aspx[.designer.vb|.vb]
│   │   ├── VR3CppApp.aspx[.designer.vb|.vb]
│   │   ├── VR3CPR.aspx[.designer.vb|.vb]
│   │   ├── VR3CPRApp.aspx[.designer.vb|.vb]
│   │   ├── VR3DwellingFire.aspx[.designer.vb|.vb]
│   │   ├── VR3DwellingFireApp.aspx[.designer.vb|.vb]
│   │   ├── VR3E2ValueReturn.aspx[.designer.vb|.vb]
│   │   ├── VR3Farm.aspx[.designer.vb|.vb]
│   │   ├── VR3FarmApp.aspx[.designer.vb|.vb]
│   │   ├── VR3Finalization.aspx[.designer.vb|.vb]
│   │   ├── VR3Home.aspx[.designer.vb|.vb]
│   │   ├── VR3HomeApp.aspx[.designer.vb|.vb]
│   │   ├── Vr3InvalidQuote.aspx[.designer.vb|.vb]
│   │   ├── VR3Umbrella.aspx[.designer.vb|.vb]
│   │   ├── VR3UmbrellaApp.aspx[.designer.vb|.vb]
│   │   ├── VR3ViewAccord.aspx[.designer.vb|.vb]
│   │   ├── VR3WCP.aspx[.designer.vb|.vb]
│   │   └── VR3WCPApp.aspx[.designer.vb|.vb]
│   │
│   ├── (Endorsement Pages)
│   │   ├── VREBillingUpdate.aspx[.designer.vb|.vb]
│   │   ├── VREBop.aspx[.designer.vb|.vb]
│   │   ├── VRECpp.aspx[.designer.vb|.vb]
│   │   └── VREPolicyInfo.aspx[.designer.vb|.vb]
│   │
│   ├── (Test/Development Pages)
│   │   ├── VRHelpMe.aspx[.designer.vb|.vb]
│   │   ├── VRHomeTEST_MGB.aspx[.designer.vb|.vb]
│   │   ├── VRTest_TPR.aspx[.designer.vb|.vb]
│   │   └── VRTest_UW.aspx[.vb]
│   │
│   ├── Web.config
│   ├── Web.Debug.config
│   └── Web.Release.config
```

---

## 8. IFM.Web.Modules (C# Library)

**Purpose:** Dependency injection and web module configurations

### Structure
```
IFM.Web.Modules/
├── Properties/
│   └── AssemblyInfo.cs
├── app.config
├── DependencyInjectionModule.cs
├── IFM.Web.Modules.csproj
└── packages.config
```

---

## 9. VrTests (Test Project)

**Purpose:** Unit and integration tests for the VelociRater system

### Structure
```
VrTests/
├── IFM Primative/
│   └── TestExtensions.cs
│
├── IFM_VR_Validation/
│   ├── ObjectValidation/
│   │   ├── AllLines/
│   │   │   ├── AddessValidatorTest.cs
│   │   │   ├── EmailValidatorTests.cs
│   │   │   ├── NameValidatorTests.cs
│   │   │   ├── PhonesValidatorTests.cs
│   │   │   └── ResidentNamesValidator.cs
│   │   │
│   │   ├── Farm/
│   │   │   ├── FarmBuildingTests.cs
│   │   │   └── FarmLocationAddressTests.cs
│   │   │
│   │   └── PersLines/
│   │       └── LOB/
│   │           ├── Common/
│   │           │   ├── AdditionalInterestListTests.cs
│   │           │   ├── AdditionalInterestTests.cs
│   │           │   ├── ApplicantListValidatorTests.cs
│   │           │   ├── ApplicantValidator.cs
│   │           │   ├── BillingInformationTests.cs
│   │           │   ├── InsuredValidatorTests.cs
│   │           │   ├── LossListValidatorTests.cs
│   │           │   ├── LossValidatorTests.cs
│   │           │   └── PriorCarrierValidatorTests.cs
│   │           │
│   │           ├── HOM/
│   │           │   ├── Coverages_HOM_ValidatorTests.cs
│   │           │   ├── PropertyUpdatesValidatorTests.cs
│   │           │   ├── PropertyValidatorTests.cs
│   │           │   ├── RVWatercraftoperatorTests.cs
│   │           │   ├── RvWatercraftTests.cs
│   │           │   ├── SectionCoverage_HOM_ValidatorTests.cs
│   │           │   └── ValidateHOMInlandMarineTests.cs
│   │           │
│   │           └── PPA/
│   │               ├── DriverListValidatorTests.cs
│   │               ├── DriverValidatorTests.cs
│   │               ├── PolicydriverLossViolationValidatorTests.cs
│   │               ├── ScheduledItemsValidator.cs
│   │               ├── VehicleListValidatorTests.cs
│   │               ├── VehicleValidatorTests.cs
│   │               └── ViolationValidatorTests.cs
│
├── InputValidation/
│   ├── CommonValidationTest.cs
│   └── InputHelpersTest.cs
│
├── Properties/
│   └── AssemblyInfo.cs
│
├── Scripts/
│   ├── Chart.js
│   └── Chart.min.js
│
├── VR Common/
│   ├── Helpers/
│   │   ├── AgencyProducers.cs
│   │   ├── HOMCreditFactorsTests.cs
│   │   ├── LossHistoryHelper_HOMTests.cs
│   │   ├── ProtectionClassLookupTest.cs
│   │   └── QuickQuoteObjectHelperTests.cs
│   │
│   └── UWQuestions/
│       └── UnderwritingQuestionsService_Tests.cs
│
├── App.config
├── packages.config
├── UWQuestions.json
├── VRQQLibBase.cs
├── VrTests.csproj
├── Web.Debug.config
└── Web.Release.config
```

---

## Lines of Business (LOB) Supported

The VelociRater system supports the following insurance lines:

### Commercial Lines
- **BOP** - Business Owner's Policy
- **CAP** - Commercial Auto Policy
- **CGL** - Commercial General Liability
- **CPP** - Commercial Package Policy
- **CPR** - Commercial Property
- **WCP** - Workers Compensation

### Personal Lines
- **PPA** - Personal Package Auto (Personal Auto)
- **HOM** - Homeowners
- **DFR** - Dwelling Fire
- **FARM** - Farm Insurance
- **FUPPUP** - Farm/Umbrella/Personal Package (Umbrella)

---

## Technology Stack

- **.NET Framework** - Solution built on .NET Framework
- **VB.NET** - Primary language for web application and common libraries
- **C#** - Used for validation, configuration, feature flags, and input validation
- **ASP.NET Web Forms** - UI framework with extensive user controls
- **JavaScript/jQuery** - Client-side scripting
- **Angular/Modern JS** - Modern components in Src/MyVr
- **HTML/CSS** - Web UI with multiple theme support
- **XML/JSON** - Configuration and data files
- **Web Services (ASMX)** - SOAP services for integrations

---

## Configuration Files

The solution includes numerous configuration files:
- **Web.config** - Main web application configuration
- **app.config** - Library configurations
- **packages.config** - NuGet package dependencies
- **DiamondStaticData.xml** - Static rating data with state/company overrides
- **diaServiceModel*.config** - WCF service configurations
- **EnterpriseLibraryConfiguration.config** - Enterprise Library settings
- **DFR_UWQuestions.json / PPA_UWQuestions.json** - Underwriting questions

---

## Notes

1. **File Naming Convention**: Most user controls follow the pattern `ctl[Name].ascx` with corresponding `.ascx.vb` (code-behind) and `.ascx.designer.vb` (designer) files.

2. **LOB Organization**: The application is heavily organized by Line of Business (LOB) with separate controls, validators, and helpers for each.

3. **Themes**: The application supports multiple visual themes (cupertino, darkness, green, orange, etc.) primarily for jQuery UI components.

4. **PDF Generation**: Uses wkhtmltopdf for generating print-friendly PDF reports.

5. **Testing**: Comprehensive test coverage with dedicated test classes for validators and helpers.

6. **Feature Flags**: Modern feature flag system implemented in IFM.VR.Flags project for controlling feature availability.

---

## File Count Summary

- **Total Projects**: 9
- **Primary Web Application**: IFM.VR.Web (extensive ASP.NET Web Forms application)
- **Support Libraries**: 5 (Common, Configuration, Flags, Validation, Web.Modules)
- **Extension Libraries**: 2 (InputValidation, PrimativeExtensions)
- **Test Projects**: 1 (VrTests)

---

**Document End**
