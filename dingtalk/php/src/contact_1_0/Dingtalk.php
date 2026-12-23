<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontact_1_0;

use AlibabaCloud\OpenApiUtil\OpenApiUtilClient;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\AddAccountMappingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\AddAccountMappingRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\AddAccountMappingResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\AddContactHideBySceneSettingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\AddContactHideBySceneSettingRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\AddContactHideBySceneSettingResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\AddEmpAttributeHideBySceneSettingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\AddEmpAttributeHideBySceneSettingRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\AddEmpAttributeHideBySceneSettingResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\AddOrgAccountOwnnessHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\AddOrgAccountOwnnessRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\AddOrgAccountOwnnessResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\AnnualCertificationAuditHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\AnnualCertificationAuditRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\AnnualCertificationAuditResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchAddActingManagerRelationsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchAddActingManagerRelationsRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchAddActingManagerRelationsResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchApproveUnionApplyHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchApproveUnionApplyRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchApproveUnionApplyResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchDelActingManagerRelationsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchDelActingManagerRelationsRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchDelActingManagerRelationsResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchGetActingManagerRelationsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchGetActingManagerRelationsRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchGetActingManagerRelationsResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchGetCustomReportLinesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchGetCustomReportLinesRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchGetCustomReportLinesResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchGetUserHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchGetUserRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchGetUserResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchGetUserShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchGetVOrgVisibleConfigsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchGetVOrgVisibleConfigsRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchGetVOrgVisibleConfigsResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchSetActingManagerRelationVOrgsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchSetActingManagerRelationVOrgsRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchSetActingManagerRelationVOrgsResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchSetCustomReportLinesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchSetCustomReportLinesRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchSetCustomReportLinesResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchSetVOrgVisibleConfigsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchSetVOrgVisibleConfigsRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchSetVOrgVisibleConfigsResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchUpdateExternalTitleHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchUpdateExternalTitleRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\BatchUpdateExternalTitleResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ChangeDingTalkIdHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ChangeDingTalkIdRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ChangeDingTalkIdResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ChangeMainAdminHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ChangeMainAdminRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ChangeMainAdminResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ChangeMainOrgHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ChangeMainOrgRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ChangeMainOrgResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\CourseFinishCourseHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\CourseFinishCourseRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\CourseFinishCourseResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\CreateCooperateOrgHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\CreateCooperateOrgRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\CreateCooperateOrgResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\CreateManagementGroupHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\CreateManagementGroupRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\CreateManagementGroupResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\CreateSecondaryManagementGroupHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\CreateSecondaryManagementGroupRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\CreateSecondaryManagementGroupResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\CreateUserGroupHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\CreateUserGroupRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\CreateUserGroupResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DelAccountMappingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DelAccountMappingRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DelAccountMappingResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteContactHideBySceneSettingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteContactHideBySceneSettingRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteContactHideBySceneSettingResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteContactHideSettingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteContactHideSettingRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteContactHideSettingResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteContactRestrictSettingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteContactRestrictSettingRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteContactRestrictSettingResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteEmpAttributeHideBySceneSettingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteEmpAttributeHideBySceneSettingRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteEmpAttributeHideBySceneSettingResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteEmpAttributeVisibilityHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteEmpAttributeVisibilityRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteEmpAttributeVisibilityResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteManagementGroupHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteManagementGroupRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteManagementGroupResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteUserGroupHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteUserGroupRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeleteUserGroupResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DelOrgAccUserOwnnessHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DelOrgAccUserOwnnessRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DelOrgAccUserOwnnessResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeptGroupSettingUpdateHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeptGroupSettingUpdateRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\DeptGroupSettingUpdateResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetAccountMappingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetAccountMappingRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetAccountMappingResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetApplyInviteInfoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetApplyInviteInfoRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetApplyInviteInfoResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetBranchAuthDataHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetBranchAuthDataRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetBranchAuthDataResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetCardInfoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetCardInfoRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetCardInfoResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetCardInUserHolderHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetCardInUserHolderRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetCardInUserHolderResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetContactBenefitUsageHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetContactBenefitUsageRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetContactBenefitUsageResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetContactHideBySceneSettingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetContactHideBySceneSettingRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetContactHideBySceneSettingResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetCooperateOrgInviteInfoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetCooperateOrgInviteInfoRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetCooperateOrgInviteInfoResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetCorpCardStyleListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetCorpCardStyleListRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetCorpCardStyleListResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetDingIdByMigrationDingIdHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetDingIdByMigrationDingIdRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetDingIdByMigrationDingIdResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetEmpAttributeHideBySceneSettingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetEmpAttributeHideBySceneSettingRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetEmpAttributeHideBySceneSettingResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetLatestDingIndexHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetLatestDingIndexRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetLatestDingIndexResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetMigrationDingIdByDingIdHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetMigrationDingIdByDingIdRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetMigrationDingIdByDingIdResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetMigrationUnionIdByUnionIdHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetMigrationUnionIdByUnionIdRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetMigrationUnionIdByUnionIdResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetOrgAuthInfoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetOrgAuthInfoRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetOrgAuthInfoResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetTranslateFileJobResultHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetTranslateFileJobResultRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetTranslateFileJobResultResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetUnionIdByMigrationUnionIdHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetUnionIdByMigrationUnionIdRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetUnionIdByMigrationUnionIdResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetUserByDingTalkIdHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetUserByDingTalkIdRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetUserByDingTalkIdResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetUserCardHolderListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetUserCardHolderListRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetUserCardHolderListResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetUserGroupHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetUserGroupRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetUserGroupResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetUserHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetUserRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetUserResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\InitVerifyEventHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\InitVerifyEventRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\InitVerifyEventResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\IsFriendHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\IsFriendRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\IsFriendResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\IsvCardEventPushHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\IsvCardEventPushRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\IsvCardEventPushResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListBasicRoleInPageHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListBasicRoleInPageRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListBasicRoleInPageResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListContactHideSettingsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListContactHideSettingsRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListContactHideSettingsResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListContactRestrictSettingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListContactRestrictSettingRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListContactRestrictSettingResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListEmpAttributeVisibilityHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListEmpAttributeVisibilityRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListEmpAttributeVisibilityResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListEmpLeaveRecordsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListEmpLeaveRecordsRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListEmpLeaveRecordsResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListManagementGroupsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListManagementGroupsRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListManagementGroupsResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListOwnedOrgByStaffIdHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListOwnedOrgByStaffIdRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListOwnedOrgByStaffIdResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListSeniorSettingsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListSeniorSettingsRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListSeniorSettingsResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListSimpleByRoleBatchHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListSimpleByRoleBatchRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListSimpleByRoleBatchResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListUserGroupMembersHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListUserGroupMembersRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListUserGroupMembersResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListUserGroupsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListUserGroupsRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ListUserGroupsResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ModifyOrgAccUserOwnnessHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ModifyOrgAccUserOwnnessRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\ModifyOrgAccUserOwnnessResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\MultiOrgPermissionGrantHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\MultiOrgPermissionGrantRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\MultiOrgPermissionGrantResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\OrgAccountMobileVisibleInOtherOrgHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\OrgAccountMobileVisibleInOtherOrgRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\OrgAccountMobileVisibleInOtherOrgResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\OrgAccountMobileVisiblePermissonHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\OrgAccountMobileVisiblePermissonRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\OrgAccountMobileVisiblePermissonResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\OrgInfoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\OrgInfoRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\OrgInfoResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\OrgInfoShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\PushVerifyEventHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\PushVerifyEventRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\PushVerifyEventResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryCardVisitorStatisticDataHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryCardVisitorStatisticDataRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryCardVisitorStatisticDataResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryCorpStatisticDataHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryCorpStatisticDataRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryCorpStatisticDataResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryCorpUserStatisticHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryCorpUserStatisticRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryCorpUserStatisticResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryResourceManagementMembersHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryResourceManagementMembersRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryResourceManagementMembersResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryStatusHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryStatusRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryStatusResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryUserManagementResourcesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryUserManagementResourcesRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryUserManagementResourcesResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryVerifyResultHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryVerifyResultRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\QueryVerifyResultResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\RecallTeamInviteHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\RecallTeamInviteRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\RecallTeamInviteResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SearchDepartmentHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SearchDepartmentRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SearchDepartmentResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SearchUserHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SearchUserRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SearchUserResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SeparateBranchOrgHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SeparateBranchOrgRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SeparateBranchOrgResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SetDisableHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SetDisableRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SetDisableResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SetEnableHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SetEnableRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SetEnableResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SignOutHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SignOutRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SignOutResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SortUserHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SortUserRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SortUserResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SubmitHandoverResourceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SubmitHandoverResourceRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\SubmitHandoverResourceResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentAddCustomTagHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentAddCustomTagRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentAddCustomTagResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentAddObjectiveTagHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentAddObjectiveTagRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentAddObjectiveTagResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentAddPersonalityTagHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentAddPersonalityTagRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentAddPersonalityTagResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentDeleteCustomTagHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentDeleteCustomTagRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentDeleteCustomTagResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentDeleteObjectiveTagHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentDeleteObjectiveTagRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentDeleteObjectiveTagResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentDeletePersonalityTagHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentDeletePersonalityTagRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentDeletePersonalityTagResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentLikeTagHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentLikeTagRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentLikeTagResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentQueryCustomTagHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentQueryCustomTagRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentQueryCustomTagResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentQueryObjectiveTagHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentQueryObjectiveTagRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentQueryObjectiveTagResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentQueryPersonalityTagHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentQueryPersonalityTagRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentQueryPersonalityTagResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentQueryTagLikeDetailListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentQueryTagLikeDetailListRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentQueryTagLikeDetailListResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentQueryTagLikeListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentQueryTagLikeListRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TalentQueryTagLikeListResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TransformToExclusiveAccountHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TransformToExclusiveAccountRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TransformToExclusiveAccountResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TransformToNormalAccountHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TransformToNormalAccountRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TransformToNormalAccountResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TranslateFileHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TranslateFileRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\TranslateFileResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UniqueQueryUserCardHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UniqueQueryUserCardRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UniqueQueryUserCardResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateBranchAttributesInCooperateHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateBranchAttributesInCooperateRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateBranchAttributesInCooperateResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateBranchVisibleSettingInCooperateHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateBranchVisibleSettingInCooperateRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateBranchVisibleSettingInCooperateResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateContactHideBySceneSettingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateContactHideBySceneSettingRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateContactHideBySceneSettingResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateContactHideSettingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateContactHideSettingRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateContactHideSettingResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateContactRestrictSettingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateContactRestrictSettingRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateContactRestrictSettingResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateDeptSettngTailFirstHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateDeptSettngTailFirstRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateDeptSettngTailFirstResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateEmpAttrbuteVisibilitySettingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateEmpAttrbuteVisibilitySettingRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateEmpAttrbuteVisibilitySettingResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateEmpAttributeHideBySceneSettingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateEmpAttributeHideBySceneSettingRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateEmpAttributeHideBySceneSettingResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateManagementGroupHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateManagementGroupRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateManagementGroupResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateSeniorSettingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateSeniorSettingRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateSeniorSettingResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateTitleAuditStatusHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateTitleAuditStatusRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateTitleAuditStatusResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateUserCustomFieldsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateUserCustomFieldsRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateUserCustomFieldsResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateUserOwnnessHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateUserOwnnessRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateUserOwnnessResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UserGroupAddStaticGroupMembersHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UserGroupAddStaticGroupMembersRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UserGroupAddStaticGroupMembersResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UserGroupRemoveStaticGroupMembersHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UserGroupRemoveStaticGroupMembersRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UserGroupRemoveStaticGroupMembersResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UserProfileHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UserProfileRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UserProfileResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UserProfileShrinkRequest;
use AlibabaCloud\Tea\Utils\Utils;
use AlibabaCloud\Tea\Utils\Utils\RuntimeOptions;
use Darabonba\GatewayDingTalk\Client;
use Darabonba\OpenApi\Models\OpenApiRequest;
use Darabonba\OpenApi\Models\Params;
use Darabonba\OpenApi\OpenApiClient;

class Dingtalk extends OpenApiClient
{
    public function __construct($config)
    {
        parent::__construct($config);
        $this->_productId = 'dingtalk';
        $gatewayClient = new Client();
        $this->_spi = $gatewayClient;
        $this->_endpointRule = '';
        if (Utils::empty_($this->_endpoint)) {
            $this->_endpoint = 'api.dingtalk.com';
        }
    }

    /**
     * @summary 创建账号映射
     *  *
     * @param AddAccountMappingRequest $request AddAccountMappingRequest
     * @param AddAccountMappingHeaders $headers AddAccountMappingHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return AddAccountMappingResponse AddAccountMappingResponse
     */
    public function addAccountMappingWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->domain)) {
            $body['domain'] = $request->domain;
        }
        if (!Utils::isUnset($request->extension)) {
            $body['extension'] = $request->extension;
        }
        if (!Utils::isUnset($request->outId)) {
            $body['outId'] = $request->outId;
        }
        if (!Utils::isUnset($request->outTenantId)) {
            $body['outTenantId'] = $request->outTenantId;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'AddAccountMapping',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/accountMappings',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AddAccountMappingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建账号映射
     *  *
     * @param AddAccountMappingRequest $request AddAccountMappingRequest
     *
     * @return AddAccountMappingResponse AddAccountMappingResponse
     */
    public function addAccountMapping($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AddAccountMappingHeaders([]);

        return $this->addAccountMappingWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 添加通讯录组织架构分场景隐藏设置
     *  *
     * @param AddContactHideBySceneSettingRequest $request AddContactHideBySceneSettingRequest
     * @param AddContactHideBySceneSettingHeaders $headers AddContactHideBySceneSettingHeaders
     * @param RuntimeOptions                      $runtime runtime options for this request RuntimeOptions
     *
     * @return AddContactHideBySceneSettingResponse AddContactHideBySceneSettingResponse
     */
    public function addContactHideBySceneSettingWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->description)) {
            $body['description'] = $request->description;
        }
        if (!Utils::isUnset($request->excludeDeptIds)) {
            $body['excludeDeptIds'] = $request->excludeDeptIds;
        }
        if (!Utils::isUnset($request->excludeTagIds)) {
            $body['excludeTagIds'] = $request->excludeTagIds;
        }
        if (!Utils::isUnset($request->excludeUserIds)) {
            $body['excludeUserIds'] = $request->excludeUserIds;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->nodeListSceneConfig)) {
            $body['nodeListSceneConfig'] = $request->nodeListSceneConfig;
        }
        if (!Utils::isUnset($request->objectDeptIds)) {
            $body['objectDeptIds'] = $request->objectDeptIds;
        }
        if (!Utils::isUnset($request->objectTagIds)) {
            $body['objectTagIds'] = $request->objectTagIds;
        }
        if (!Utils::isUnset($request->objectUserIds)) {
            $body['objectUserIds'] = $request->objectUserIds;
        }
        if (!Utils::isUnset($request->profileSceneConfig)) {
            $body['profileSceneConfig'] = $request->profileSceneConfig;
        }
        if (!Utils::isUnset($request->searchSceneConfig)) {
            $body['searchSceneConfig'] = $request->searchSceneConfig;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'AddContactHideBySceneSetting',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/organizations/hides/settings',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AddContactHideBySceneSettingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 添加通讯录组织架构分场景隐藏设置
     *  *
     * @param AddContactHideBySceneSettingRequest $request AddContactHideBySceneSettingRequest
     *
     * @return AddContactHideBySceneSettingResponse AddContactHideBySceneSettingResponse
     */
    public function addContactHideBySceneSetting($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AddContactHideBySceneSettingHeaders([]);

        return $this->addContactHideBySceneSettingWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 添加员工属性分场景隐藏设置
     *  *
     * @param AddEmpAttributeHideBySceneSettingRequest $request AddEmpAttributeHideBySceneSettingRequest
     * @param AddEmpAttributeHideBySceneSettingHeaders $headers AddEmpAttributeHideBySceneSettingHeaders
     * @param RuntimeOptions                           $runtime runtime options for this request RuntimeOptions
     *
     * @return AddEmpAttributeHideBySceneSettingResponse AddEmpAttributeHideBySceneSettingResponse
     */
    public function addEmpAttributeHideBySceneSettingWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->chatSubtitleConfig)) {
            $body['chatSubtitleConfig'] = $request->chatSubtitleConfig;
        }
        if (!Utils::isUnset($request->description)) {
            $body['description'] = $request->description;
        }
        if (!Utils::isUnset($request->excludeDeptIds)) {
            $body['excludeDeptIds'] = $request->excludeDeptIds;
        }
        if (!Utils::isUnset($request->excludeTagIds)) {
            $body['excludeTagIds'] = $request->excludeTagIds;
        }
        if (!Utils::isUnset($request->excludeUserIds)) {
            $body['excludeUserIds'] = $request->excludeUserIds;
        }
        if (!Utils::isUnset($request->hideFields)) {
            $body['hideFields'] = $request->hideFields;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->objectDeptIds)) {
            $body['objectDeptIds'] = $request->objectDeptIds;
        }
        if (!Utils::isUnset($request->objectTagIds)) {
            $body['objectTagIds'] = $request->objectTagIds;
        }
        if (!Utils::isUnset($request->objectUserIds)) {
            $body['objectUserIds'] = $request->objectUserIds;
        }
        if (!Utils::isUnset($request->profileSceneConfig)) {
            $body['profileSceneConfig'] = $request->profileSceneConfig;
        }
        if (!Utils::isUnset($request->searchSceneConfig)) {
            $body['searchSceneConfig'] = $request->searchSceneConfig;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'AddEmpAttributeHideBySceneSetting',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/empAttributes/hides/settings',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AddEmpAttributeHideBySceneSettingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 添加员工属性分场景隐藏设置
     *  *
     * @param AddEmpAttributeHideBySceneSettingRequest $request AddEmpAttributeHideBySceneSettingRequest
     *
     * @return AddEmpAttributeHideBySceneSettingResponse AddEmpAttributeHideBySceneSettingResponse
     */
    public function addEmpAttributeHideBySceneSetting($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AddEmpAttributeHideBySceneSettingHeaders([]);

        return $this->addEmpAttributeHideBySceneSettingWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 新增企业账号工作状态
     *  *
     * @param AddOrgAccountOwnnessRequest $request AddOrgAccountOwnnessRequest
     * @param AddOrgAccountOwnnessHeaders $headers AddOrgAccountOwnnessHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return AddOrgAccountOwnnessResponse AddOrgAccountOwnnessResponse
     */
    public function addOrgAccountOwnnessWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $body = [];
        if (!Utils::isUnset($request->endTime)) {
            $body['endTime'] = $request->endTime;
        }
        if (!Utils::isUnset($request->ownenssType)) {
            $body['ownenssType'] = $request->ownenssType;
        }
        if (!Utils::isUnset($request->ownnessId)) {
            $body['ownnessId'] = $request->ownnessId;
        }
        if (!Utils::isUnset($request->startTime)) {
            $body['startTime'] = $request->startTime;
        }
        if (!Utils::isUnset($request->text)) {
            $body['text'] = $request->text;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'AddOrgAccountOwnness',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccounts/owness',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AddOrgAccountOwnnessResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 新增企业账号工作状态
     *  *
     * @param AddOrgAccountOwnnessRequest $request AddOrgAccountOwnnessRequest
     *
     * @return AddOrgAccountOwnnessResponse AddOrgAccountOwnnessResponse
     */
    public function addOrgAccountOwnness($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AddOrgAccountOwnnessHeaders([]);

        return $this->addOrgAccountOwnnessWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 年检认证审核
     *  *
     * @param AnnualCertificationAuditRequest $request AnnualCertificationAuditRequest
     * @param AnnualCertificationAuditHeaders $headers AnnualCertificationAuditHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return AnnualCertificationAuditResponse AnnualCertificationAuditResponse
     */
    public function annualCertificationAuditWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->applicantMobile)) {
            $body['applicantMobile'] = $request->applicantMobile;
        }
        if (!Utils::isUnset($request->applicantName)) {
            $body['applicantName'] = $request->applicantName;
        }
        if (!Utils::isUnset($request->applicationLetter)) {
            $body['applicationLetter'] = $request->applicationLetter;
        }
        if (!Utils::isUnset($request->authStatus)) {
            $body['authStatus'] = $request->authStatus;
        }
        if (!Utils::isUnset($request->certificateType)) {
            $body['certificateType'] = $request->certificateType;
        }
        if (!Utils::isUnset($request->corpName)) {
            $body['corpName'] = $request->corpName;
        }
        if (!Utils::isUnset($request->depositaryBank)) {
            $body['depositaryBank'] = $request->depositaryBank;
        }
        if (!Utils::isUnset($request->extension)) {
            $body['extension'] = $request->extension;
        }
        if (!Utils::isUnset($request->legalPerson)) {
            $body['legalPerson'] = $request->legalPerson;
        }
        if (!Utils::isUnset($request->licenseNumber)) {
            $body['licenseNumber'] = $request->licenseNumber;
        }
        if (!Utils::isUnset($request->licenseUrl)) {
            $body['licenseUrl'] = $request->licenseUrl;
        }
        if (!Utils::isUnset($request->orderId)) {
            $body['orderId'] = $request->orderId;
        }
        if (!Utils::isUnset($request->publicAccount)) {
            $body['publicAccount'] = $request->publicAccount;
        }
        if (!Utils::isUnset($request->reasonCode)) {
            $body['reasonCode'] = $request->reasonCode;
        }
        if (!Utils::isUnset($request->reasonMsg)) {
            $body['reasonMsg'] = $request->reasonMsg;
        }
        if (!Utils::isUnset($request->tag)) {
            $body['tag'] = $request->tag;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'AnnualCertificationAudit',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/organizations/authorities/audit',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AnnualCertificationAuditResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 年检认证审核
     *  *
     * @param AnnualCertificationAuditRequest $request AnnualCertificationAuditRequest
     *
     * @return AnnualCertificationAuditResponse AnnualCertificationAuditResponse
     */
    public function annualCertificationAudit($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AnnualCertificationAuditHeaders([]);

        return $this->annualCertificationAuditWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量添加虚线归属关系
     *  *
     * @param BatchAddActingManagerRelationsRequest $request BatchAddActingManagerRelationsRequest
     * @param BatchAddActingManagerRelationsHeaders $headers BatchAddActingManagerRelationsHeaders
     * @param RuntimeOptions                        $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchAddActingManagerRelationsResponse BatchAddActingManagerRelationsResponse
     */
    public function batchAddActingManagerRelationsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->items)) {
            $body['items'] = $request->items;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'BatchAddActingManagerRelations',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/empRelation/batchAddActingManagerRelations',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchAddActingManagerRelationsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量添加虚线归属关系
     *  *
     * @param BatchAddActingManagerRelationsRequest $request BatchAddActingManagerRelationsRequest
     *
     * @return BatchAddActingManagerRelationsResponse BatchAddActingManagerRelationsResponse
     */
    public function batchAddActingManagerRelations($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchAddActingManagerRelationsHeaders([]);

        return $this->batchAddActingManagerRelationsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量同意(合作空间/集团)的关联申请
     *  *
     * @param BatchApproveUnionApplyRequest $request BatchApproveUnionApplyRequest
     * @param BatchApproveUnionApplyHeaders $headers BatchApproveUnionApplyHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchApproveUnionApplyResponse BatchApproveUnionApplyResponse
     */
    public function batchApproveUnionApplyWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => Utils::toArray($request->body),
        ]);
        $params = new Params([
            'action' => 'BatchApproveUnionApply',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/cooperateCorps/unionApplications/approve',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchApproveUnionApplyResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量同意(合作空间/集团)的关联申请
     *  *
     * @param BatchApproveUnionApplyRequest $request BatchApproveUnionApplyRequest
     *
     * @return BatchApproveUnionApplyResponse BatchApproveUnionApplyResponse
     */
    public function batchApproveUnionApply($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchApproveUnionApplyHeaders([]);

        return $this->batchApproveUnionApplyWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量删除虚线归属关系
     *  *
     * @param BatchDelActingManagerRelationsRequest $request BatchDelActingManagerRelationsRequest
     * @param BatchDelActingManagerRelationsHeaders $headers BatchDelActingManagerRelationsHeaders
     * @param RuntimeOptions                        $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchDelActingManagerRelationsResponse BatchDelActingManagerRelationsResponse
     */
    public function batchDelActingManagerRelationsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->items)) {
            $body['items'] = $request->items;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'BatchDelActingManagerRelations',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/empRelation/batchDelActingManagerRelations',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchDelActingManagerRelationsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量删除虚线归属关系
     *  *
     * @param BatchDelActingManagerRelationsRequest $request BatchDelActingManagerRelationsRequest
     *
     * @return BatchDelActingManagerRelationsResponse BatchDelActingManagerRelationsResponse
     */
    public function batchDelActingManagerRelations($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchDelActingManagerRelationsHeaders([]);

        return $this->batchDelActingManagerRelationsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量查询虚线归属关系（含vOrg数据）
     *  *
     * @param BatchGetActingManagerRelationsRequest $request BatchGetActingManagerRelationsRequest
     * @param BatchGetActingManagerRelationsHeaders $headers BatchGetActingManagerRelationsHeaders
     * @param RuntimeOptions                        $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchGetActingManagerRelationsResponse BatchGetActingManagerRelationsResponse
     */
    public function batchGetActingManagerRelationsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->staffIds)) {
            $body['staffIds'] = $request->staffIds;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'BatchGetActingManagerRelations',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/empRelation/batchGetActingManagerRelations',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchGetActingManagerRelationsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量查询虚线归属关系（含vOrg数据）
     *  *
     * @param BatchGetActingManagerRelationsRequest $request BatchGetActingManagerRelationsRequest
     *
     * @return BatchGetActingManagerRelationsResponse BatchGetActingManagerRelationsResponse
     */
    public function batchGetActingManagerRelations($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchGetActingManagerRelationsHeaders([]);

        return $this->batchGetActingManagerRelationsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量查询自定义汇报线
     *  *
     * @param BatchGetCustomReportLinesRequest $request BatchGetCustomReportLinesRequest
     * @param BatchGetCustomReportLinesHeaders $headers BatchGetCustomReportLinesHeaders
     * @param RuntimeOptions                   $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchGetCustomReportLinesResponse BatchGetCustomReportLinesResponse
     */
    public function batchGetCustomReportLinesWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->staffIds)) {
            $body['staffIds'] = $request->staffIds;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'BatchGetCustomReportLines',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/empRelation/batchGetCustomReportLines',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchGetCustomReportLinesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量查询自定义汇报线
     *  *
     * @param BatchGetCustomReportLinesRequest $request BatchGetCustomReportLinesRequest
     *
     * @return BatchGetCustomReportLinesResponse BatchGetCustomReportLinesResponse
     */
    public function batchGetCustomReportLines($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchGetCustomReportLinesHeaders([]);

        return $this->batchGetCustomReportLinesWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量查询用户信息
     *  *
     * @param BatchGetUserRequest $tmpReq  BatchGetUserRequest
     * @param BatchGetUserHeaders $headers BatchGetUserHeaders
     * @param RuntimeOptions      $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchGetUserResponse BatchGetUserResponse
     */
    public function batchGetUserWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new BatchGetUserShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->userIdList)) {
            $request->userIdListShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->userIdList, 'userIdList', 'json');
        }
        $query = [];
        if (!Utils::isUnset($request->permissionCode)) {
            $query['permissionCode'] = $request->permissionCode;
        }
        if (!Utils::isUnset($request->userIdListShrink)) {
            $query['userIdList'] = $request->userIdListShrink;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'BatchGetUser',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/users/batch/get',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchGetUserResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量查询用户信息
     *  *
     * @param BatchGetUserRequest $request BatchGetUserRequest
     *
     * @return BatchGetUserResponse BatchGetUserResponse
     */
    public function batchGetUser($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchGetUserHeaders([]);

        return $this->batchGetUserWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量查询vOrg可见性白名单
     *  *
     * @param BatchGetVOrgVisibleConfigsRequest $request BatchGetVOrgVisibleConfigsRequest
     * @param BatchGetVOrgVisibleConfigsHeaders $headers BatchGetVOrgVisibleConfigsHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchGetVOrgVisibleConfigsResponse BatchGetVOrgVisibleConfigsResponse
     */
    public function batchGetVOrgVisibleConfigsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->staffIds)) {
            $body['staffIds'] = $request->staffIds;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'BatchGetVOrgVisibleConfigs',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/empRelation/batchGetVOrgVisibleConfigs',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchGetVOrgVisibleConfigsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量查询vOrg可见性白名单
     *  *
     * @param BatchGetVOrgVisibleConfigsRequest $request BatchGetVOrgVisibleConfigsRequest
     *
     * @return BatchGetVOrgVisibleConfigsResponse BatchGetVOrgVisibleConfigsResponse
     */
    public function batchGetVOrgVisibleConfigs($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchGetVOrgVisibleConfigsHeaders([]);

        return $this->batchGetVOrgVisibleConfigsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量设置虚线归属关系vOrg数据
     *  *
     * @param BatchSetActingManagerRelationVOrgsRequest $request BatchSetActingManagerRelationVOrgsRequest
     * @param BatchSetActingManagerRelationVOrgsHeaders $headers BatchSetActingManagerRelationVOrgsHeaders
     * @param RuntimeOptions                            $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchSetActingManagerRelationVOrgsResponse BatchSetActingManagerRelationVOrgsResponse
     */
    public function batchSetActingManagerRelationVOrgsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->items)) {
            $body['items'] = $request->items;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'BatchSetActingManagerRelationVOrgs',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/empRelation/batchSetActingManagerRelationVOrgs',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchSetActingManagerRelationVOrgsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量设置虚线归属关系vOrg数据
     *  *
     * @param BatchSetActingManagerRelationVOrgsRequest $request BatchSetActingManagerRelationVOrgsRequest
     *
     * @return BatchSetActingManagerRelationVOrgsResponse BatchSetActingManagerRelationVOrgsResponse
     */
    public function batchSetActingManagerRelationVOrgs($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchSetActingManagerRelationVOrgsHeaders([]);

        return $this->batchSetActingManagerRelationVOrgsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量设置自定义汇报线
     *  *
     * @param BatchSetCustomReportLinesRequest $request BatchSetCustomReportLinesRequest
     * @param BatchSetCustomReportLinesHeaders $headers BatchSetCustomReportLinesHeaders
     * @param RuntimeOptions                   $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchSetCustomReportLinesResponse BatchSetCustomReportLinesResponse
     */
    public function batchSetCustomReportLinesWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->items)) {
            $body['items'] = $request->items;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'BatchSetCustomReportLines',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/empRelation/batchSetCustomReportLines',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchSetCustomReportLinesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量设置自定义汇报线
     *  *
     * @param BatchSetCustomReportLinesRequest $request BatchSetCustomReportLinesRequest
     *
     * @return BatchSetCustomReportLinesResponse BatchSetCustomReportLinesResponse
     */
    public function batchSetCustomReportLines($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchSetCustomReportLinesHeaders([]);

        return $this->batchSetCustomReportLinesWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量设置vOrg可见性白名单
     *  *
     * @param BatchSetVOrgVisibleConfigsRequest $request BatchSetVOrgVisibleConfigsRequest
     * @param BatchSetVOrgVisibleConfigsHeaders $headers BatchSetVOrgVisibleConfigsHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchSetVOrgVisibleConfigsResponse BatchSetVOrgVisibleConfigsResponse
     */
    public function batchSetVOrgVisibleConfigsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->items)) {
            $body['items'] = $request->items;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'BatchSetVOrgVisibleConfigs',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/empRelation/batchSetVOrgVisibleConfigs',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchSetVOrgVisibleConfigsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量设置vOrg可见性白名单
     *  *
     * @param BatchSetVOrgVisibleConfigsRequest $request BatchSetVOrgVisibleConfigsRequest
     *
     * @return BatchSetVOrgVisibleConfigsResponse BatchSetVOrgVisibleConfigsResponse
     */
    public function batchSetVOrgVisibleConfigs($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchSetVOrgVisibleConfigsHeaders([]);

        return $this->batchSetVOrgVisibleConfigsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量修改企业员工对外职位信息
     *  *
     * @param BatchUpdateExternalTitleRequest $request BatchUpdateExternalTitleRequest
     * @param BatchUpdateExternalTitleHeaders $headers BatchUpdateExternalTitleHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchUpdateExternalTitleResponse BatchUpdateExternalTitleResponse
     */
    public function batchUpdateExternalTitleWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->operatorUserId)) {
            $body['operatorUserId'] = $request->operatorUserId;
        }
        if (!Utils::isUnset($request->updateTitleModelList)) {
            $body['updateTitleModelList'] = $request->updateTitleModelList;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'BatchUpdateExternalTitle',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/externalTitles',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchUpdateExternalTitleResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量修改企业员工对外职位信息
     *  *
     * @param BatchUpdateExternalTitleRequest $request BatchUpdateExternalTitleRequest
     *
     * @return BatchUpdateExternalTitleResponse BatchUpdateExternalTitleResponse
     */
    public function batchUpdateExternalTitle($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchUpdateExternalTitleHeaders([]);

        return $this->batchUpdateExternalTitleWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 修改钉钉号
     *  *
     * @param ChangeDingTalkIdRequest $request ChangeDingTalkIdRequest
     * @param ChangeDingTalkIdHeaders $headers ChangeDingTalkIdHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return ChangeDingTalkIdResponse ChangeDingTalkIdResponse
     */
    public function changeDingTalkIdWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->dingTalkId)) {
            $body['dingTalkId'] = $request->dingTalkId;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'ChangeDingTalkId',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccounts/dingTalkIds/change',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ChangeDingTalkIdResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 修改钉钉号
     *  *
     * @param ChangeDingTalkIdRequest $request ChangeDingTalkIdRequest
     *
     * @return ChangeDingTalkIdResponse ChangeDingTalkIdResponse
     */
    public function changeDingTalkId($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ChangeDingTalkIdHeaders([]);

        return $this->changeDingTalkIdWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 专属帐号转交主管理员(创建者)
     *  *
     * @param ChangeMainAdminRequest $request ChangeMainAdminRequest
     * @param ChangeMainAdminHeaders $headers ChangeMainAdminHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return ChangeMainAdminResponse ChangeMainAdminResponse
     */
    public function changeMainAdminWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->effectCorpId)) {
            $body['effectCorpId'] = $request->effectCorpId;
        }
        if (!Utils::isUnset($request->sourceUserId)) {
            $body['sourceUserId'] = $request->sourceUserId;
        }
        if (!Utils::isUnset($request->targetUserId)) {
            $body['targetUserId'] = $request->targetUserId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'ChangeMainAdmin',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccounts/mainAdministrators/change',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'none',
        ]);

        return ChangeMainAdminResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 专属帐号转交主管理员(创建者)
     *  *
     * @param ChangeMainAdminRequest $request ChangeMainAdminRequest
     *
     * @return ChangeMainAdminResponse ChangeMainAdminResponse
     */
    public function changeMainAdmin($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ChangeMainAdminHeaders([]);

        return $this->changeMainAdminWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 企业账号修改主企业
     *  *
     * @param ChangeMainOrgRequest $request ChangeMainOrgRequest
     * @param ChangeMainOrgHeaders $headers ChangeMainOrgHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return ChangeMainOrgResponse ChangeMainOrgResponse
     */
    public function changeMainOrgWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->newMainCorpId)) {
            $body['newMainCorpId'] = $request->newMainCorpId;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'ChangeMainOrg',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccounts/mainOrgs/change',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ChangeMainOrgResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 企业账号修改主企业
     *  *
     * @param ChangeMainOrgRequest $request ChangeMainOrgRequest
     *
     * @return ChangeMainOrgResponse ChangeMainOrgResponse
     */
    public function changeMainOrg($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ChangeMainOrgHeaders([]);

        return $this->changeMainOrgWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 考证上钉-isv-证书颁发接口
     *  *
     * @param CourseFinishCourseRequest $request CourseFinishCourseRequest
     * @param CourseFinishCourseHeaders $headers CourseFinishCourseHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return CourseFinishCourseResponse CourseFinishCourseResponse
     */
    public function courseFinishCourseWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->certId)) {
            $body['certId'] = $request->certId;
        }
        if (!Utils::isUnset($request->certMediaBase64)) {
            $body['certMediaBase64'] = $request->certMediaBase64;
        }
        if (!Utils::isUnset($request->courseId)) {
            $body['courseId'] = $request->courseId;
        }
        if (!Utils::isUnset($request->status)) {
            $body['status'] = $request->status;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'CourseFinishCourse',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/course/finishCourse',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CourseFinishCourseResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 考证上钉-isv-证书颁发接口
     *  *
     * @param CourseFinishCourseRequest $request CourseFinishCourseRequest
     *
     * @return CourseFinishCourseResponse CourseFinishCourseResponse
     */
    public function courseFinishCourse($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CourseFinishCourseHeaders([]);

        return $this->courseFinishCourseWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建合作空间
     *  *
     * @param CreateCooperateOrgRequest $request CreateCooperateOrgRequest
     * @param CreateCooperateOrgHeaders $headers CreateCooperateOrgHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateCooperateOrgResponse CreateCooperateOrgResponse
     */
    public function createCooperateOrgWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->industryCode)) {
            $body['industryCode'] = $request->industryCode;
        }
        if (!Utils::isUnset($request->logoMediaId)) {
            $body['logoMediaId'] = $request->logoMediaId;
        }
        if (!Utils::isUnset($request->orgName)) {
            $body['orgName'] = $request->orgName;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'CreateCooperateOrg',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/cooperateCorps',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return CreateCooperateOrgResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建合作空间
     *  *
     * @param CreateCooperateOrgRequest $request CreateCooperateOrgRequest
     *
     * @return CreateCooperateOrgResponse CreateCooperateOrgResponse
     */
    public function createCooperateOrg($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateCooperateOrgHeaders([]);

        return $this->createCooperateOrgWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建管理组
     *  *
     * @param CreateManagementGroupRequest $request CreateManagementGroupRequest
     * @param CreateManagementGroupHeaders $headers CreateManagementGroupHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateManagementGroupResponse CreateManagementGroupResponse
     */
    public function createManagementGroupWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->groupName)) {
            $body['groupName'] = $request->groupName;
        }
        if (!Utils::isUnset($request->members)) {
            $body['members'] = $request->members;
        }
        if (!Utils::isUnset($request->resourceIds)) {
            $body['resourceIds'] = $request->resourceIds;
        }
        if (!Utils::isUnset($request->scope)) {
            $body['scope'] = $request->scope;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'CreateManagementGroup',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/managementGroups',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return CreateManagementGroupResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建管理组
     *  *
     * @param CreateManagementGroupRequest $request CreateManagementGroupRequest
     *
     * @return CreateManagementGroupResponse CreateManagementGroupResponse
     */
    public function createManagementGroup($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateManagementGroupHeaders([]);

        return $this->createManagementGroupWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 子管理员创建管理组
     *  *
     * @param CreateSecondaryManagementGroupRequest $request CreateSecondaryManagementGroupRequest
     * @param CreateSecondaryManagementGroupHeaders $headers CreateSecondaryManagementGroupHeaders
     * @param RuntimeOptions                        $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateSecondaryManagementGroupResponse CreateSecondaryManagementGroupResponse
     */
    public function createSecondaryManagementGroupWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $body = [];
        if (!Utils::isUnset($request->groupName)) {
            $body['groupName'] = $request->groupName;
        }
        if (!Utils::isUnset($request->members)) {
            $body['members'] = $request->members;
        }
        if (!Utils::isUnset($request->resourceIds)) {
            $body['resourceIds'] = $request->resourceIds;
        }
        if (!Utils::isUnset($request->scope)) {
            $body['scope'] = $request->scope;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'CreateSecondaryManagementGroup',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/secondaryAdministrators/managementGroups',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateSecondaryManagementGroupResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 子管理员创建管理组
     *  *
     * @param CreateSecondaryManagementGroupRequest $request CreateSecondaryManagementGroupRequest
     *
     * @return CreateSecondaryManagementGroupResponse CreateSecondaryManagementGroupResponse
     */
    public function createSecondaryManagementGroup($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateSecondaryManagementGroupHeaders([]);

        return $this->createSecondaryManagementGroupWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建用户组
     *  *
     * @param CreateUserGroupRequest $request CreateUserGroupRequest
     * @param CreateUserGroupHeaders $headers CreateUserGroupHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateUserGroupResponse CreateUserGroupResponse
     */
    public function createUserGroupWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->clientShow)) {
            $body['clientShow'] = $request->clientShow;
        }
        if (!Utils::isUnset($request->description)) {
            $body['description'] = $request->description;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'CreateUserGroup',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/userGroups/create',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateUserGroupResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建用户组
     *  *
     * @param CreateUserGroupRequest $request CreateUserGroupRequest
     *
     * @return CreateUserGroupResponse CreateUserGroupResponse
     */
    public function createUserGroup($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateUserGroupHeaders([]);

        return $this->createUserGroupWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 删除账号映射
     *  *
     * @param DelAccountMappingRequest $request DelAccountMappingRequest
     * @param DelAccountMappingHeaders $headers DelAccountMappingHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return DelAccountMappingResponse DelAccountMappingResponse
     */
    public function delAccountMappingWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->domain)) {
            $query['domain'] = $request->domain;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'DelAccountMapping',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/accountMappings',
            'method' => 'DELETE',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DelAccountMappingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除账号映射
     *  *
     * @param DelAccountMappingRequest $request DelAccountMappingRequest
     *
     * @return DelAccountMappingResponse DelAccountMappingResponse
     */
    public function delAccountMapping($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DelAccountMappingHeaders([]);

        return $this->delAccountMappingWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 删除企业账号工作状态
     *  *
     * @param DelOrgAccUserOwnnessRequest $request DelOrgAccUserOwnnessRequest
     * @param DelOrgAccUserOwnnessHeaders $headers DelOrgAccUserOwnnessHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return DelOrgAccUserOwnnessResponse DelOrgAccUserOwnnessResponse
     */
    public function delOrgAccUserOwnnessWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->ownenssType)) {
            $query['ownenssType'] = $request->ownenssType;
        }
        if (!Utils::isUnset($request->ownnessId)) {
            $query['ownnessId'] = $request->ownnessId;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'DelOrgAccUserOwnness',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccounts/ownness',
            'method' => 'DELETE',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DelOrgAccUserOwnnessResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除企业账号工作状态
     *  *
     * @param DelOrgAccUserOwnnessRequest $request DelOrgAccUserOwnnessRequest
     *
     * @return DelOrgAccUserOwnnessResponse DelOrgAccUserOwnnessResponse
     */
    public function delOrgAccUserOwnness($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DelOrgAccUserOwnnessHeaders([]);

        return $this->delOrgAccUserOwnnessWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 删除通讯录组织架构分场景隐藏设置
     *  *
     * @param string                                 $settingId
     * @param DeleteContactHideBySceneSettingRequest $request   DeleteContactHideBySceneSettingRequest
     * @param DeleteContactHideBySceneSettingHeaders $headers   DeleteContactHideBySceneSettingHeaders
     * @param RuntimeOptions                         $runtime   runtime options for this request RuntimeOptions
     *
     * @return DeleteContactHideBySceneSettingResponse DeleteContactHideBySceneSettingResponse
     */
    public function deleteContactHideBySceneSettingWithOptions($settingId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'DeleteContactHideBySceneSetting',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/organizations/hides/settings/' . $settingId . '',
            'method' => 'DELETE',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DeleteContactHideBySceneSettingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除通讯录组织架构分场景隐藏设置
     *  *
     * @param string                                 $settingId
     * @param DeleteContactHideBySceneSettingRequest $request   DeleteContactHideBySceneSettingRequest
     *
     * @return DeleteContactHideBySceneSettingResponse DeleteContactHideBySceneSettingResponse
     */
    public function deleteContactHideBySceneSetting($settingId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteContactHideBySceneSettingHeaders([]);

        return $this->deleteContactHideBySceneSettingWithOptions($settingId, $request, $headers, $runtime);
    }

    /**
     * @summary 删除通讯录隐藏设置
     *  *
     * @param string                          $settingId
     * @param DeleteContactHideSettingRequest $request   DeleteContactHideSettingRequest
     * @param DeleteContactHideSettingHeaders $headers   DeleteContactHideSettingHeaders
     * @param RuntimeOptions                  $runtime   runtime options for this request RuntimeOptions
     *
     * @return DeleteContactHideSettingResponse DeleteContactHideSettingResponse
     */
    public function deleteContactHideSettingWithOptions($settingId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'DeleteContactHideSetting',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/contactHideSettings/' . $settingId . '',
            'method' => 'DELETE',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return DeleteContactHideSettingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除通讯录隐藏设置
     *  *
     * @param string                          $settingId
     * @param DeleteContactHideSettingRequest $request   DeleteContactHideSettingRequest
     *
     * @return DeleteContactHideSettingResponse DeleteContactHideSettingResponse
     */
    public function deleteContactHideSetting($settingId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteContactHideSettingHeaders([]);

        return $this->deleteContactHideSettingWithOptions($settingId, $request, $headers, $runtime);
    }

    /**
     * @summary 删除限制查看通讯录设置
     *  *
     * @param string                              $settingId
     * @param DeleteContactRestrictSettingRequest $request   DeleteContactRestrictSettingRequest
     * @param DeleteContactRestrictSettingHeaders $headers   DeleteContactRestrictSettingHeaders
     * @param RuntimeOptions                      $runtime   runtime options for this request RuntimeOptions
     *
     * @return DeleteContactRestrictSettingResponse DeleteContactRestrictSettingResponse
     */
    public function deleteContactRestrictSettingWithOptions($settingId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'DeleteContactRestrictSetting',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/restrictions/settings/' . $settingId . '',
            'method' => 'DELETE',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DeleteContactRestrictSettingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除限制查看通讯录设置
     *  *
     * @param string                              $settingId
     * @param DeleteContactRestrictSettingRequest $request   DeleteContactRestrictSettingRequest
     *
     * @return DeleteContactRestrictSettingResponse DeleteContactRestrictSettingResponse
     */
    public function deleteContactRestrictSetting($settingId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteContactRestrictSettingHeaders([]);

        return $this->deleteContactRestrictSettingWithOptions($settingId, $request, $headers, $runtime);
    }

    /**
     * @summary 删除员工属性分场景隐藏设置
     *  *
     * @param string                                      $settingId
     * @param DeleteEmpAttributeHideBySceneSettingRequest $request   DeleteEmpAttributeHideBySceneSettingRequest
     * @param DeleteEmpAttributeHideBySceneSettingHeaders $headers   DeleteEmpAttributeHideBySceneSettingHeaders
     * @param RuntimeOptions                              $runtime   runtime options for this request RuntimeOptions
     *
     * @return DeleteEmpAttributeHideBySceneSettingResponse DeleteEmpAttributeHideBySceneSettingResponse
     */
    public function deleteEmpAttributeHideBySceneSettingWithOptions($settingId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'DeleteEmpAttributeHideBySceneSetting',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/empAttributes/hides/settings/' . $settingId . '',
            'method' => 'DELETE',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DeleteEmpAttributeHideBySceneSettingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除员工属性分场景隐藏设置
     *  *
     * @param string                                      $settingId
     * @param DeleteEmpAttributeHideBySceneSettingRequest $request   DeleteEmpAttributeHideBySceneSettingRequest
     *
     * @return DeleteEmpAttributeHideBySceneSettingResponse DeleteEmpAttributeHideBySceneSettingResponse
     */
    public function deleteEmpAttributeHideBySceneSetting($settingId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteEmpAttributeHideBySceneSettingHeaders([]);

        return $this->deleteEmpAttributeHideBySceneSettingWithOptions($settingId, $request, $headers, $runtime);
    }

    /**
     * @summary 删除员工字段可见性设置
     *  *
     * @param string                              $settingId
     * @param DeleteEmpAttributeVisibilityRequest $request   DeleteEmpAttributeVisibilityRequest
     * @param DeleteEmpAttributeVisibilityHeaders $headers   DeleteEmpAttributeVisibilityHeaders
     * @param RuntimeOptions                      $runtime   runtime options for this request RuntimeOptions
     *
     * @return DeleteEmpAttributeVisibilityResponse DeleteEmpAttributeVisibilityResponse
     */
    public function deleteEmpAttributeVisibilityWithOptions($settingId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'DeleteEmpAttributeVisibility',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/staffAttributes/visibilitySettings/' . $settingId . '',
            'method' => 'DELETE',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return DeleteEmpAttributeVisibilityResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除员工字段可见性设置
     *  *
     * @param string                              $settingId
     * @param DeleteEmpAttributeVisibilityRequest $request   DeleteEmpAttributeVisibilityRequest
     *
     * @return DeleteEmpAttributeVisibilityResponse DeleteEmpAttributeVisibilityResponse
     */
    public function deleteEmpAttributeVisibility($settingId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteEmpAttributeVisibilityHeaders([]);

        return $this->deleteEmpAttributeVisibilityWithOptions($settingId, $request, $headers, $runtime);
    }

    /**
     * @summary 删除管理组
     *  *
     * @param string                       $groupId
     * @param DeleteManagementGroupRequest $request DeleteManagementGroupRequest
     * @param DeleteManagementGroupHeaders $headers DeleteManagementGroupHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return DeleteManagementGroupResponse DeleteManagementGroupResponse
     */
    public function deleteManagementGroupWithOptions($groupId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'DeleteManagementGroup',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/managementGroups/' . $groupId . '',
            'method' => 'DELETE',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return DeleteManagementGroupResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除管理组
     *  *
     * @param string                       $groupId
     * @param DeleteManagementGroupRequest $request DeleteManagementGroupRequest
     *
     * @return DeleteManagementGroupResponse DeleteManagementGroupResponse
     */
    public function deleteManagementGroup($groupId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteManagementGroupHeaders([]);

        return $this->deleteManagementGroupWithOptions($groupId, $request, $headers, $runtime);
    }

    /**
     * @summary 删除静态用户组
     *  *
     * @param DeleteUserGroupRequest $request DeleteUserGroupRequest
     * @param DeleteUserGroupHeaders $headers DeleteUserGroupHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return DeleteUserGroupResponse DeleteUserGroupResponse
     */
    public function deleteUserGroupWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->groupCode)) {
            $body['groupCode'] = $request->groupCode;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'DeleteUserGroup',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/userGroups/delete',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DeleteUserGroupResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除静态用户组
     *  *
     * @param DeleteUserGroupRequest $request DeleteUserGroupRequest
     *
     * @return DeleteUserGroupResponse DeleteUserGroupResponse
     */
    public function deleteUserGroup($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteUserGroupHeaders([]);

        return $this->deleteUserGroupWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新部门群设置
     *  *
     * @param DeptGroupSettingUpdateRequest $request DeptGroupSettingUpdateRequest
     * @param DeptGroupSettingUpdateHeaders $headers DeptGroupSettingUpdateHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return DeptGroupSettingUpdateResponse DeptGroupSettingUpdateResponse
     */
    public function deptGroupSettingUpdateWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->deptId)) {
            $body['deptId'] = $request->deptId;
        }
        if (!Utils::isUnset($request->groupContainHiddenDept)) {
            $body['groupContainHiddenDept'] = $request->groupContainHiddenDept;
        }
        if (!Utils::isUnset($request->groupContainHrmEmployeeTypeLabels)) {
            $body['groupContainHrmEmployeeTypeLabels'] = $request->groupContainHrmEmployeeTypeLabels;
        }
        if (!Utils::isUnset($request->groupContainOuterDept)) {
            $body['groupContainOuterDept'] = $request->groupContainOuterDept;
        }
        if (!Utils::isUnset($request->groupContainSubDept)) {
            $body['groupContainSubDept'] = $request->groupContainSubDept;
        }
        if (!Utils::isUnset($request->permissionCode)) {
            $body['permissionCode'] = $request->permissionCode;
        }
        if (!Utils::isUnset($request->syncMembers)) {
            $body['syncMembers'] = $request->syncMembers;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'DeptGroupSettingUpdate',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/departmentGroup/update',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DeptGroupSettingUpdateResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新部门群设置
     *  *
     * @param DeptGroupSettingUpdateRequest $request DeptGroupSettingUpdateRequest
     *
     * @return DeptGroupSettingUpdateResponse DeptGroupSettingUpdateResponse
     */
    public function deptGroupSettingUpdate($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeptGroupSettingUpdateHeaders([]);

        return $this->deptGroupSettingUpdateWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取账号映射
     *  *
     * @param GetAccountMappingRequest $request GetAccountMappingRequest
     * @param GetAccountMappingHeaders $headers GetAccountMappingHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return GetAccountMappingResponse GetAccountMappingResponse
     */
    public function getAccountMappingWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->domain)) {
            $query['domain'] = $request->domain;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'GetAccountMapping',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/accountMappings',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetAccountMappingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取账号映射
     *  *
     * @param GetAccountMappingRequest $request GetAccountMappingRequest
     *
     * @return GetAccountMappingResponse GetAccountMappingResponse
     */
    public function getAccountMapping($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetAccountMappingHeaders([]);

        return $this->getAccountMappingWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取企业的邀请信息，如果传部门ID则邀请链接为邀请加入部门，否则加入根部门；如果企业未开启邀请或者链接申请加入邀请链接为null
     *  *
     * @param GetApplyInviteInfoRequest $request GetApplyInviteInfoRequest
     * @param GetApplyInviteInfoHeaders $headers GetApplyInviteInfoHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return GetApplyInviteInfoResponse GetApplyInviteInfoResponse
     */
    public function getApplyInviteInfoWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->deptId)) {
            $query['deptId'] = $request->deptId;
        }
        if (!Utils::isUnset($request->inviterUserId)) {
            $query['inviterUserId'] = $request->inviterUserId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'GetApplyInviteInfo',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/invites/infos',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return GetApplyInviteInfoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取企业的邀请信息，如果传部门ID则邀请链接为邀请加入部门，否则加入根部门；如果企业未开启邀请或者链接申请加入邀请链接为null
     *  *
     * @param GetApplyInviteInfoRequest $request GetApplyInviteInfoRequest
     *
     * @return GetApplyInviteInfoResponse GetApplyInviteInfoResponse
     */
    public function getApplyInviteInfo($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetApplyInviteInfoHeaders([]);

        return $this->getApplyInviteInfoWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分支授权主干的行业数据
     *  *
     * @param GetBranchAuthDataRequest $request GetBranchAuthDataRequest
     * @param GetBranchAuthDataHeaders $headers GetBranchAuthDataHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return GetBranchAuthDataResponse GetBranchAuthDataResponse
     */
    public function getBranchAuthDataWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->branchCorpId)) {
            $query['branchCorpId'] = $request->branchCorpId;
        }
        if (!Utils::isUnset($request->code)) {
            $query['code'] = $request->code;
        }
        $body = [];
        if (!Utils::isUnset($request->body)) {
            $body['body'] = $request->body;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'GetBranchAuthData',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/branchAuthDatas/search',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return GetBranchAuthDataResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分支授权主干的行业数据
     *  *
     * @param GetBranchAuthDataRequest $request GetBranchAuthDataRequest
     *
     * @return GetBranchAuthDataResponse GetBranchAuthDataResponse
     */
    public function getBranchAuthData($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetBranchAuthDataHeaders([]);

        return $this->getBranchAuthDataWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询用户名片夹中的某张名片信息
     *  *
     * @param string                     $cardId
     * @param GetCardInUserHolderRequest $request GetCardInUserHolderRequest
     * @param GetCardInUserHolderHeaders $headers GetCardInUserHolderHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return GetCardInUserHolderResponse GetCardInUserHolderResponse
     */
    public function getCardInUserHolderWithOptions($cardId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'GetCardInUserHolder',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/cards/holders/infos/' . $cardId . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetCardInUserHolderResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询用户名片夹中的某张名片信息
     *  *
     * @param string                     $cardId
     * @param GetCardInUserHolderRequest $request GetCardInUserHolderRequest
     *
     * @return GetCardInUserHolderResponse GetCardInUserHolderResponse
     */
    public function getCardInUserHolder($cardId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetCardInUserHolderHeaders([]);

        return $this->getCardInUserHolderWithOptions($cardId, $request, $headers, $runtime);
    }

    /**
     * @summary 查询用户名片信息
     *  *
     * @param string             $cardId
     * @param GetCardInfoRequest $request GetCardInfoRequest
     * @param GetCardInfoHeaders $headers GetCardInfoHeaders
     * @param RuntimeOptions     $runtime runtime options for this request RuntimeOptions
     *
     * @return GetCardInfoResponse GetCardInfoResponse
     */
    public function getCardInfoWithOptions($cardId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'GetCardInfo',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/cards/infos/' . $cardId . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetCardInfoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询用户名片信息
     *  *
     * @param string             $cardId
     * @param GetCardInfoRequest $request GetCardInfoRequest
     *
     * @return GetCardInfoResponse GetCardInfoResponse
     */
    public function getCardInfo($cardId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetCardInfoHeaders([]);

        return $this->getCardInfoWithOptions($cardId, $request, $headers, $runtime);
    }

    /**
     * @summary 查询企业账号、通讯录及高管模式的实际用量和额度
     *  *
     * @param GetContactBenefitUsageRequest $request GetContactBenefitUsageRequest
     * @param GetContactBenefitUsageHeaders $headers GetContactBenefitUsageHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return GetContactBenefitUsageResponse GetContactBenefitUsageResponse
     */
    public function getContactBenefitUsageWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'GetContactBenefitUsage',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/exclusiveBenefitUsage',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetContactBenefitUsageResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询企业账号、通讯录及高管模式的实际用量和额度
     *  *
     * @param GetContactBenefitUsageRequest $request GetContactBenefitUsageRequest
     *
     * @return GetContactBenefitUsageResponse GetContactBenefitUsageResponse
     */
    public function getContactBenefitUsage($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetContactBenefitUsageHeaders([]);

        return $this->getContactBenefitUsageWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取通讯录组织架构分场景隐藏设置
     *  *
     * @param string                              $settingId
     * @param GetContactHideBySceneSettingRequest $request   GetContactHideBySceneSettingRequest
     * @param GetContactHideBySceneSettingHeaders $headers   GetContactHideBySceneSettingHeaders
     * @param RuntimeOptions                      $runtime   runtime options for this request RuntimeOptions
     *
     * @return GetContactHideBySceneSettingResponse GetContactHideBySceneSettingResponse
     */
    public function getContactHideBySceneSettingWithOptions($settingId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'GetContactHideBySceneSetting',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/organizations/hides/settings/' . $settingId . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetContactHideBySceneSettingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取通讯录组织架构分场景隐藏设置
     *  *
     * @param string                              $settingId
     * @param GetContactHideBySceneSettingRequest $request   GetContactHideBySceneSettingRequest
     *
     * @return GetContactHideBySceneSettingResponse GetContactHideBySceneSettingResponse
     */
    public function getContactHideBySceneSetting($settingId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetContactHideBySceneSettingHeaders([]);

        return $this->getContactHideBySceneSettingWithOptions($settingId, $request, $headers, $runtime);
    }

    /**
     * @summary 获取邀请加入合作空间链接，分享链接之后企业可以申请加入
     *  *
     * @param string                           $cooperateCorpId
     * @param GetCooperateOrgInviteInfoRequest $request         GetCooperateOrgInviteInfoRequest
     * @param GetCooperateOrgInviteInfoHeaders $headers         GetCooperateOrgInviteInfoHeaders
     * @param RuntimeOptions                   $runtime         runtime options for this request RuntimeOptions
     *
     * @return GetCooperateOrgInviteInfoResponse GetCooperateOrgInviteInfoResponse
     */
    public function getCooperateOrgInviteInfoWithOptions($cooperateCorpId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'GetCooperateOrgInviteInfo',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/cooperateCorps/' . $cooperateCorpId . '/inviteInfos',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetCooperateOrgInviteInfoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取邀请加入合作空间链接，分享链接之后企业可以申请加入
     *  *
     * @param string                           $cooperateCorpId
     * @param GetCooperateOrgInviteInfoRequest $request         GetCooperateOrgInviteInfoRequest
     *
     * @return GetCooperateOrgInviteInfoResponse GetCooperateOrgInviteInfoResponse
     */
    public function getCooperateOrgInviteInfo($cooperateCorpId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetCooperateOrgInviteInfoHeaders([]);

        return $this->getCooperateOrgInviteInfoWithOptions($cooperateCorpId, $request, $headers, $runtime);
    }

    /**
     * @summary 查询企业模板列表
     *  *
     * @param GetCorpCardStyleListRequest $request GetCorpCardStyleListRequest
     * @param GetCorpCardStyleListHeaders $headers GetCorpCardStyleListHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return GetCorpCardStyleListResponse GetCorpCardStyleListResponse
     */
    public function getCorpCardStyleListWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'GetCorpCardStyleList',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/cards/styles/lists',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetCorpCardStyleListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询企业模板列表
     *  *
     * @param GetCorpCardStyleListRequest $request GetCorpCardStyleListRequest
     *
     * @return GetCorpCardStyleListResponse GetCorpCardStyleListResponse
     */
    public function getCorpCardStyleList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetCorpCardStyleListHeaders([]);

        return $this->getCorpCardStyleListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 普通帐号迁移为专属帐号后，根据迁移后的dingId查询原dingId
     *  *
     * @param GetDingIdByMigrationDingIdRequest $request GetDingIdByMigrationDingIdRequest
     * @param GetDingIdByMigrationDingIdHeaders $headers GetDingIdByMigrationDingIdHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return GetDingIdByMigrationDingIdResponse GetDingIdByMigrationDingIdResponse
     */
    public function getDingIdByMigrationDingIdWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->migrationDingId)) {
            $query['migrationDingId'] = $request->migrationDingId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'GetDingIdByMigrationDingId',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccount/getDingIdByMigrationDingIds',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetDingIdByMigrationDingIdResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 普通帐号迁移为专属帐号后，根据迁移后的dingId查询原dingId
     *  *
     * @param GetDingIdByMigrationDingIdRequest $request GetDingIdByMigrationDingIdRequest
     *
     * @return GetDingIdByMigrationDingIdResponse GetDingIdByMigrationDingIdResponse
     */
    public function getDingIdByMigrationDingId($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetDingIdByMigrationDingIdHeaders([]);

        return $this->getDingIdByMigrationDingIdWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取员工属性分场景隐藏设置
     *  *
     * @param string                                   $settingId
     * @param GetEmpAttributeHideBySceneSettingRequest $request   GetEmpAttributeHideBySceneSettingRequest
     * @param GetEmpAttributeHideBySceneSettingHeaders $headers   GetEmpAttributeHideBySceneSettingHeaders
     * @param RuntimeOptions                           $runtime   runtime options for this request RuntimeOptions
     *
     * @return GetEmpAttributeHideBySceneSettingResponse GetEmpAttributeHideBySceneSettingResponse
     */
    public function getEmpAttributeHideBySceneSettingWithOptions($settingId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'GetEmpAttributeHideBySceneSetting',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/empAttributes/hides/settings/' . $settingId . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetEmpAttributeHideBySceneSettingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取员工属性分场景隐藏设置
     *  *
     * @param string                                   $settingId
     * @param GetEmpAttributeHideBySceneSettingRequest $request   GetEmpAttributeHideBySceneSettingRequest
     *
     * @return GetEmpAttributeHideBySceneSettingResponse GetEmpAttributeHideBySceneSettingResponse
     */
    public function getEmpAttributeHideBySceneSetting($settingId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetEmpAttributeHideBySceneSettingHeaders([]);

        return $this->getEmpAttributeHideBySceneSettingWithOptions($settingId, $request, $headers, $runtime);
    }

    /**
     * @summary 获取企业最新的钉钉指数
     *  *
     * @param GetLatestDingIndexRequest $request GetLatestDingIndexRequest
     * @param GetLatestDingIndexHeaders $headers GetLatestDingIndexHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return GetLatestDingIndexResponse GetLatestDingIndexResponse
     */
    public function getLatestDingIndexWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'GetLatestDingIndex',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/dingIndexs',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return GetLatestDingIndexResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取企业最新的钉钉指数
     *  *
     * @param GetLatestDingIndexRequest $request GetLatestDingIndexRequest
     *
     * @return GetLatestDingIndexResponse GetLatestDingIndexResponse
     */
    public function getLatestDingIndex($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetLatestDingIndexHeaders([]);

        return $this->getLatestDingIndexWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 普通帐号迁移为专属帐号后，根据原dingId查询迁移后的dingId
     *  *
     * @param GetMigrationDingIdByDingIdRequest $request GetMigrationDingIdByDingIdRequest
     * @param GetMigrationDingIdByDingIdHeaders $headers GetMigrationDingIdByDingIdHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return GetMigrationDingIdByDingIdResponse GetMigrationDingIdByDingIdResponse
     */
    public function getMigrationDingIdByDingIdWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->dingId)) {
            $query['dingId'] = $request->dingId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'GetMigrationDingIdByDingId',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccount/getMigrationDingIdByDingIds',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetMigrationDingIdByDingIdResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 普通帐号迁移为专属帐号后，根据原dingId查询迁移后的dingId
     *  *
     * @param GetMigrationDingIdByDingIdRequest $request GetMigrationDingIdByDingIdRequest
     *
     * @return GetMigrationDingIdByDingIdResponse GetMigrationDingIdByDingIdResponse
     */
    public function getMigrationDingIdByDingId($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetMigrationDingIdByDingIdHeaders([]);

        return $this->getMigrationDingIdByDingIdWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 普通帐号迁移为专属帐号后，根据原unionId查询迁移后的unionId
     *  *
     * @param GetMigrationUnionIdByUnionIdRequest $request GetMigrationUnionIdByUnionIdRequest
     * @param GetMigrationUnionIdByUnionIdHeaders $headers GetMigrationUnionIdByUnionIdHeaders
     * @param RuntimeOptions                      $runtime runtime options for this request RuntimeOptions
     *
     * @return GetMigrationUnionIdByUnionIdResponse GetMigrationUnionIdByUnionIdResponse
     */
    public function getMigrationUnionIdByUnionIdWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->unionId)) {
            $query['unionId'] = $request->unionId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'GetMigrationUnionIdByUnionId',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccount/getMigrationUnionIdByUnionIds',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetMigrationUnionIdByUnionIdResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 普通帐号迁移为专属帐号后，根据原unionId查询迁移后的unionId
     *  *
     * @param GetMigrationUnionIdByUnionIdRequest $request GetMigrationUnionIdByUnionIdRequest
     *
     * @return GetMigrationUnionIdByUnionIdResponse GetMigrationUnionIdByUnionIdResponse
     */
    public function getMigrationUnionIdByUnionId($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetMigrationUnionIdByUnionIdHeaders([]);

        return $this->getMigrationUnionIdByUnionIdWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询企业认证信息
     *  *
     * @param GetOrgAuthInfoRequest $request GetOrgAuthInfoRequest
     * @param GetOrgAuthInfoHeaders $headers GetOrgAuthInfoHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return GetOrgAuthInfoResponse GetOrgAuthInfoResponse
     */
    public function getOrgAuthInfoWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->targetCorpId)) {
            $query['targetCorpId'] = $request->targetCorpId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'GetOrgAuthInfo',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/organizations/authInfos',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetOrgAuthInfoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询企业认证信息
     *  *
     * @param GetOrgAuthInfoRequest $request GetOrgAuthInfoRequest
     *
     * @return GetOrgAuthInfoResponse GetOrgAuthInfoResponse
     */
    public function getOrgAuthInfo($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetOrgAuthInfoHeaders([]);

        return $this->getOrgAuthInfoWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取异步文件内容转译结果
     *  *
     * @param GetTranslateFileJobResultRequest $request GetTranslateFileJobResultRequest
     * @param GetTranslateFileJobResultHeaders $headers GetTranslateFileJobResultHeaders
     * @param RuntimeOptions                   $runtime runtime options for this request RuntimeOptions
     *
     * @return GetTranslateFileJobResultResponse GetTranslateFileJobResultResponse
     */
    public function getTranslateFileJobResultWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->jobId)) {
            $query['jobId'] = $request->jobId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'GetTranslateFileJobResult',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/files/translateResults',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetTranslateFileJobResultResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取异步文件内容转译结果
     *  *
     * @param GetTranslateFileJobResultRequest $request GetTranslateFileJobResultRequest
     *
     * @return GetTranslateFileJobResultResponse GetTranslateFileJobResultResponse
     */
    public function getTranslateFileJobResult($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetTranslateFileJobResultHeaders([]);

        return $this->getTranslateFileJobResultWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 普通帐号迁移为专属帐号后，根据迁移后的unionId查询原unionId
     *  *
     * @param GetUnionIdByMigrationUnionIdRequest $request GetUnionIdByMigrationUnionIdRequest
     * @param GetUnionIdByMigrationUnionIdHeaders $headers GetUnionIdByMigrationUnionIdHeaders
     * @param RuntimeOptions                      $runtime runtime options for this request RuntimeOptions
     *
     * @return GetUnionIdByMigrationUnionIdResponse GetUnionIdByMigrationUnionIdResponse
     */
    public function getUnionIdByMigrationUnionIdWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->migrationUnionId)) {
            $query['migrationUnionId'] = $request->migrationUnionId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'GetUnionIdByMigrationUnionId',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccount/getUnionIdByMigrationUnionIds',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetUnionIdByMigrationUnionIdResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 普通帐号迁移为专属帐号后，根据迁移后的unionId查询原unionId
     *  *
     * @param GetUnionIdByMigrationUnionIdRequest $request GetUnionIdByMigrationUnionIdRequest
     *
     * @return GetUnionIdByMigrationUnionIdResponse GetUnionIdByMigrationUnionIdResponse
     */
    public function getUnionIdByMigrationUnionId($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetUnionIdByMigrationUnionIdHeaders([]);

        return $this->getUnionIdByMigrationUnionIdWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取用户个人信息
     *  *
     * @param string         $unionId
     * @param GetUserRequest $request GetUserRequest
     * @param GetUserHeaders $headers GetUserHeaders
     * @param RuntimeOptions $runtime runtime options for this request RuntimeOptions
     *
     * @return GetUserResponse GetUserResponse
     */
    public function getUserWithOptions($unionId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'GetUser',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/users/' . $unionId . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetUserResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取用户个人信息
     *  *
     * @param string         $unionId
     * @param GetUserRequest $request GetUserRequest
     *
     * @return GetUserResponse GetUserResponse
     */
    public function getUser($unionId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetUserHeaders([]);

        return $this->getUserWithOptions($unionId, $request, $headers, $runtime);
    }

    /**
     * @summary 根据钉钉号获取员工信息
     *  *
     * @param GetUserByDingTalkIdRequest $request GetUserByDingTalkIdRequest
     * @param GetUserByDingTalkIdHeaders $headers GetUserByDingTalkIdHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return GetUserByDingTalkIdResponse GetUserByDingTalkIdResponse
     */
    public function getUserByDingTalkIdWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->dingtalkId)) {
            $query['dingtalkId'] = $request->dingtalkId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'GetUserByDingTalkId',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/user/getByDingTalkId',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetUserByDingTalkIdResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据钉钉号获取员工信息
     *  *
     * @param GetUserByDingTalkIdRequest $request GetUserByDingTalkIdRequest
     *
     * @return GetUserByDingTalkIdResponse GetUserByDingTalkIdResponse
     */
    public function getUserByDingTalkId($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetUserByDingTalkIdHeaders([]);

        return $this->getUserByDingTalkIdWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询用户名片夹信息
     *  *
     * @param GetUserCardHolderListRequest $request GetUserCardHolderListRequest
     * @param GetUserCardHolderListHeaders $headers GetUserCardHolderListHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return GetUserCardHolderListResponse GetUserCardHolderListResponse
     */
    public function getUserCardHolderListWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'GetUserCardHolderList',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/cards/holders/lists',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetUserCardHolderListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询用户名片夹信息
     *  *
     * @param GetUserCardHolderListRequest $request GetUserCardHolderListRequest
     *
     * @return GetUserCardHolderListResponse GetUserCardHolderListResponse
     */
    public function getUserCardHolderList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetUserCardHolderListHeaders([]);

        return $this->getUserCardHolderListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询用户组详情
     *  *
     * @param GetUserGroupRequest $request GetUserGroupRequest
     * @param GetUserGroupHeaders $headers GetUserGroupHeaders
     * @param RuntimeOptions      $runtime runtime options for this request RuntimeOptions
     *
     * @return GetUserGroupResponse GetUserGroupResponse
     */
    public function getUserGroupWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->groupCode)) {
            $query['groupCode'] = $request->groupCode;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'GetUserGroup',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/userGroups/getUserGroup',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetUserGroupResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询用户组详情
     *  *
     * @param GetUserGroupRequest $request GetUserGroupRequest
     *
     * @return GetUserGroupResponse GetUserGroupResponse
     */
    public function getUserGroup($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetUserGroupHeaders([]);

        return $this->getUserGroupWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 初始化核身事件
     *  *
     * @param InitVerifyEventRequest $request InitVerifyEventRequest
     * @param InitVerifyEventHeaders $headers InitVerifyEventHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return InitVerifyEventResponse InitVerifyEventResponse
     */
    public function initVerifyEventWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->callerDeviceId)) {
            $body['callerDeviceId'] = $request->callerDeviceId;
        }
        if (!Utils::isUnset($request->factorCodeList)) {
            $body['factorCodeList'] = $request->factorCodeList;
        }
        if (!Utils::isUnset($request->state)) {
            $body['state'] = $request->state;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'InitVerifyEvent',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/verifyIdentities/verifyEvents/init',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return InitVerifyEventResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 初始化核身事件
     *  *
     * @param InitVerifyEventRequest $request InitVerifyEventRequest
     *
     * @return InitVerifyEventResponse InitVerifyEventResponse
     */
    public function initVerifyEvent($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new InitVerifyEventHeaders([]);

        return $this->initVerifyEventWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 判断某用户跟给定专属账号是否存在好友关系
     *  *
     * @param IsFriendRequest $request IsFriendRequest
     * @param IsFriendHeaders $headers IsFriendHeaders
     * @param RuntimeOptions  $runtime runtime options for this request RuntimeOptions
     *
     * @return IsFriendResponse IsFriendResponse
     */
    public function isFriendWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->mobileNo)) {
            $body['mobileNo'] = $request->mobileNo;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'IsFriend',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/relationships/friends/judge',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return IsFriendResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 判断某用户跟给定专属账号是否存在好友关系
     *  *
     * @param IsFriendRequest $request IsFriendRequest
     *
     * @return IsFriendResponse IsFriendResponse
     */
    public function isFriend($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new IsFriendHeaders([]);

        return $this->isFriendWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 名片事件推送
     *  *
     * @param IsvCardEventPushRequest $request IsvCardEventPushRequest
     * @param IsvCardEventPushHeaders $headers IsvCardEventPushHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return IsvCardEventPushResponse IsvCardEventPushResponse
     */
    public function isvCardEventPushWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->isvCardId)) {
            $query['isvCardId'] = $request->isvCardId;
        }
        if (!Utils::isUnset($request->isvToken)) {
            $query['isvToken'] = $request->isvToken;
        }
        if (!Utils::isUnset($request->isvUid)) {
            $query['isvUid'] = $request->isvUid;
        }
        $body = [];
        if (!Utils::isUnset($request->eventParams)) {
            $body['eventParams'] = $request->eventParams;
        }
        if (!Utils::isUnset($request->eventType)) {
            $body['eventType'] = $request->eventType;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'IsvCardEventPush',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/cards/events/push',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return IsvCardEventPushResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 名片事件推送
     *  *
     * @param IsvCardEventPushRequest $request IsvCardEventPushRequest
     *
     * @return IsvCardEventPushResponse IsvCardEventPushResponse
     */
    public function isvCardEventPush($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new IsvCardEventPushHeaders([]);

        return $this->isvCardEventPushWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 拉取管理组基本信息列表分页接口
     *  *
     * @param ListBasicRoleInPageRequest $request ListBasicRoleInPageRequest
     * @param ListBasicRoleInPageHeaders $headers ListBasicRoleInPageHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return ListBasicRoleInPageResponse ListBasicRoleInPageResponse
     */
    public function listBasicRoleInPageWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->agentId)) {
            $query['agentId'] = $request->agentId;
        }
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'ListBasicRoleInPage',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/rbac/administrativeGroups/baseInfos',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListBasicRoleInPageResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 拉取管理组基本信息列表分页接口
     *  *
     * @param ListBasicRoleInPageRequest $request ListBasicRoleInPageRequest
     *
     * @return ListBasicRoleInPageResponse ListBasicRoleInPageResponse
     */
    public function listBasicRoleInPage($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListBasicRoleInPageHeaders([]);

        return $this->listBasicRoleInPageWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取通讯录隐藏设置
     *  *
     * @param ListContactHideSettingsRequest $request ListContactHideSettingsRequest
     * @param ListContactHideSettingsHeaders $headers ListContactHideSettingsHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return ListContactHideSettingsResponse ListContactHideSettingsResponse
     */
    public function listContactHideSettingsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'ListContactHideSettings',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/contactHideSettings',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return ListContactHideSettingsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取通讯录隐藏设置
     *  *
     * @param ListContactHideSettingsRequest $request ListContactHideSettingsRequest
     *
     * @return ListContactHideSettingsResponse ListContactHideSettingsResponse
     */
    public function listContactHideSettings($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListContactHideSettingsHeaders([]);

        return $this->listContactHideSettingsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取限制查看通讯录设置列表
     *  *
     * @param ListContactRestrictSettingRequest $request ListContactRestrictSettingRequest
     * @param ListContactRestrictSettingHeaders $headers ListContactRestrictSettingHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return ListContactRestrictSettingResponse ListContactRestrictSettingResponse
     */
    public function listContactRestrictSettingWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'ListContactRestrictSetting',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/restrictions/settings',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListContactRestrictSettingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取限制查看通讯录设置列表
     *  *
     * @param ListContactRestrictSettingRequest $request ListContactRestrictSettingRequest
     *
     * @return ListContactRestrictSettingResponse ListContactRestrictSettingResponse
     */
    public function listContactRestrictSetting($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListContactRestrictSettingHeaders([]);

        return $this->listContactRestrictSettingWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取员工字段可见性设置
     *  *
     * @param ListEmpAttributeVisibilityRequest $request ListEmpAttributeVisibilityRequest
     * @param ListEmpAttributeVisibilityHeaders $headers ListEmpAttributeVisibilityHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return ListEmpAttributeVisibilityResponse ListEmpAttributeVisibilityResponse
     */
    public function listEmpAttributeVisibilityWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'ListEmpAttributeVisibility',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/staffAttributes/visibilitySettings',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListEmpAttributeVisibilityResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取员工字段可见性设置
     *  *
     * @param ListEmpAttributeVisibilityRequest $request ListEmpAttributeVisibilityRequest
     *
     * @return ListEmpAttributeVisibilityResponse ListEmpAttributeVisibilityResponse
     */
    public function listEmpAttributeVisibility($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListEmpAttributeVisibilityHeaders([]);

        return $this->listEmpAttributeVisibilityWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询离职记录
     *  *
     * @param ListEmpLeaveRecordsRequest $request ListEmpLeaveRecordsRequest
     * @param ListEmpLeaveRecordsHeaders $headers ListEmpLeaveRecordsHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return ListEmpLeaveRecordsResponse ListEmpLeaveRecordsResponse
     */
    public function listEmpLeaveRecordsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->endTime)) {
            $query['endTime'] = $request->endTime;
        }
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->startTime)) {
            $query['startTime'] = $request->startTime;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'ListEmpLeaveRecords',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/empLeaveRecords',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListEmpLeaveRecordsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询离职记录
     *  *
     * @param ListEmpLeaveRecordsRequest $request ListEmpLeaveRecordsRequest
     *
     * @return ListEmpLeaveRecordsResponse ListEmpLeaveRecordsResponse
     */
    public function listEmpLeaveRecords($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListEmpLeaveRecordsHeaders([]);

        return $this->listEmpLeaveRecordsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分页查询管理组
     *  *
     * @param ListManagementGroupsRequest $request ListManagementGroupsRequest
     * @param ListManagementGroupsHeaders $headers ListManagementGroupsHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return ListManagementGroupsResponse ListManagementGroupsResponse
     */
    public function listManagementGroupsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'ListManagementGroups',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/managementGroups',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return ListManagementGroupsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分页查询管理组
     *  *
     * @param ListManagementGroupsRequest $request ListManagementGroupsRequest
     *
     * @return ListManagementGroupsResponse ListManagementGroupsResponse
     */
    public function listManagementGroups($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListManagementGroupsHeaders([]);

        return $this->listManagementGroupsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询专属帐号拥有的组织(作为创建者的组织)
     *  *
     * @param ListOwnedOrgByStaffIdRequest $request ListOwnedOrgByStaffIdRequest
     * @param ListOwnedOrgByStaffIdHeaders $headers ListOwnedOrgByStaffIdHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return ListOwnedOrgByStaffIdResponse ListOwnedOrgByStaffIdResponse
     */
    public function listOwnedOrgByStaffIdWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'ListOwnedOrgByStaffId',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccounts/ownedOrganizations',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListOwnedOrgByStaffIdResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询专属帐号拥有的组织(作为创建者的组织)
     *  *
     * @param ListOwnedOrgByStaffIdRequest $request ListOwnedOrgByStaffIdRequest
     *
     * @return ListOwnedOrgByStaffIdResponse ListOwnedOrgByStaffIdResponse
     */
    public function listOwnedOrgByStaffId($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListOwnedOrgByStaffIdHeaders([]);

        return $this->listOwnedOrgByStaffIdWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取员工高管设置
     *  *
     * @param ListSeniorSettingsRequest $request ListSeniorSettingsRequest
     * @param ListSeniorSettingsHeaders $headers ListSeniorSettingsHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return ListSeniorSettingsResponse ListSeniorSettingsResponse
     */
    public function listSeniorSettingsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->permissionCode)) {
            $query['permissionCode'] = $request->permissionCode;
        }
        if (!Utils::isUnset($request->seniorStaffId)) {
            $query['seniorStaffId'] = $request->seniorStaffId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'ListSeniorSettings',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/seniorSettings',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListSeniorSettingsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取员工高管设置
     *  *
     * @param ListSeniorSettingsRequest $request ListSeniorSettingsRequest
     *
     * @return ListSeniorSettingsResponse ListSeniorSettingsResponse
     */
    public function listSeniorSettings($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListSeniorSettingsHeaders([]);

        return $this->listSeniorSettingsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取批量角色下的员工列表
     *  *
     * @param ListSimpleByRoleBatchRequest $request ListSimpleByRoleBatchRequest
     * @param ListSimpleByRoleBatchHeaders $headers ListSimpleByRoleBatchHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return ListSimpleByRoleBatchResponse ListSimpleByRoleBatchResponse
     */
    public function listSimpleByRoleBatchWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->offset)) {
            $body['offset'] = $request->offset;
        }
        if (!Utils::isUnset($request->permissionCode)) {
            $body['permissionCode'] = $request->permissionCode;
        }
        if (!Utils::isUnset($request->roleIds)) {
            $body['roleIds'] = $request->roleIds;
        }
        if (!Utils::isUnset($request->size)) {
            $body['size'] = $request->size;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'ListSimpleByRoleBatch',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/role/listEmpsByRoles',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListSimpleByRoleBatchResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取批量角色下的员工列表
     *  *
     * @param ListSimpleByRoleBatchRequest $request ListSimpleByRoleBatchRequest
     *
     * @return ListSimpleByRoleBatchResponse ListSimpleByRoleBatchResponse
     */
    public function listSimpleByRoleBatch($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListSimpleByRoleBatchHeaders([]);

        return $this->listSimpleByRoleBatchWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询用户组成员列表
     *  *
     * @param ListUserGroupMembersRequest $request ListUserGroupMembersRequest
     * @param ListUserGroupMembersHeaders $headers ListUserGroupMembersHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return ListUserGroupMembersResponse ListUserGroupMembersResponse
     */
    public function listUserGroupMembersWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->groupCode)) {
            $query['groupCode'] = $request->groupCode;
        }
        if (!Utils::isUnset($request->offset)) {
            $query['offset'] = $request->offset;
        }
        if (!Utils::isUnset($request->size)) {
            $query['size'] = $request->size;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'ListUserGroupMembers',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/userGroups/listUserGroupMembers',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListUserGroupMembersResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询用户组成员列表
     *  *
     * @param ListUserGroupMembersRequest $request ListUserGroupMembersRequest
     *
     * @return ListUserGroupMembersResponse ListUserGroupMembersResponse
     */
    public function listUserGroupMembers($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListUserGroupMembersHeaders([]);

        return $this->listUserGroupMembersWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询用户组列表
     *  *
     * @param ListUserGroupsRequest $request ListUserGroupsRequest
     * @param ListUserGroupsHeaders $headers ListUserGroupsHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return ListUserGroupsResponse ListUserGroupsResponse
     */
    public function listUserGroupsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->groupType)) {
            $query['groupType'] = $request->groupType;
        }
        if (!Utils::isUnset($request->offset)) {
            $query['offset'] = $request->offset;
        }
        if (!Utils::isUnset($request->size)) {
            $query['size'] = $request->size;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'ListUserGroups',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/userGroups/listUserGroups',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListUserGroupsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询用户组列表
     *  *
     * @param ListUserGroupsRequest $request ListUserGroupsRequest
     *
     * @return ListUserGroupsResponse ListUserGroupsResponse
     */
    public function listUserGroups($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListUserGroupsHeaders([]);

        return $this->listUserGroupsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新企业账号工作状态
     *  *
     * @param ModifyOrgAccUserOwnnessRequest $request ModifyOrgAccUserOwnnessRequest
     * @param ModifyOrgAccUserOwnnessHeaders $headers ModifyOrgAccUserOwnnessHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return ModifyOrgAccUserOwnnessResponse ModifyOrgAccUserOwnnessResponse
     */
    public function modifyOrgAccUserOwnnessWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $body = [];
        if (!Utils::isUnset($request->endTime)) {
            $body['endTime'] = $request->endTime;
        }
        if (!Utils::isUnset($request->ownenssType)) {
            $body['ownenssType'] = $request->ownenssType;
        }
        if (!Utils::isUnset($request->ownnessId)) {
            $body['ownnessId'] = $request->ownnessId;
        }
        if (!Utils::isUnset($request->startTime)) {
            $body['startTime'] = $request->startTime;
        }
        if (!Utils::isUnset($request->text)) {
            $body['text'] = $request->text;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'ModifyOrgAccUserOwnness',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccounts/owness',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ModifyOrgAccUserOwnnessResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新企业账号工作状态
     *  *
     * @param ModifyOrgAccUserOwnnessRequest $request ModifyOrgAccUserOwnnessRequest
     *
     * @return ModifyOrgAccUserOwnnessResponse ModifyOrgAccUserOwnnessResponse
     */
    public function modifyOrgAccUserOwnness($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ModifyOrgAccUserOwnnessHeaders([]);

        return $this->modifyOrgAccUserOwnnessWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 授权专属帐号可加入多组织
     *  *
     * @param MultiOrgPermissionGrantRequest $request MultiOrgPermissionGrantRequest
     * @param MultiOrgPermissionGrantHeaders $headers MultiOrgPermissionGrantHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return MultiOrgPermissionGrantResponse MultiOrgPermissionGrantResponse
     */
    public function multiOrgPermissionGrantWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->grantDeptIdList)) {
            $body['grantDeptIdList'] = $request->grantDeptIdList;
        }
        if (!Utils::isUnset($request->joinCorpId)) {
            $body['joinCorpId'] = $request->joinCorpId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'MultiOrgPermissionGrant',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccounts/multiOrgPermissions/auth',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'none',
        ]);

        return MultiOrgPermissionGrantResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 授权专属帐号可加入多组织
     *  *
     * @param MultiOrgPermissionGrantRequest $request MultiOrgPermissionGrantRequest
     *
     * @return MultiOrgPermissionGrantResponse MultiOrgPermissionGrantResponse
     */
    public function multiOrgPermissionGrant($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new MultiOrgPermissionGrantHeaders([]);

        return $this->multiOrgPermissionGrantWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 授权其他组织查看本组织的企业账号信息
     *  *
     * @param OrgAccountMobileVisibleInOtherOrgRequest $request OrgAccountMobileVisibleInOtherOrgRequest
     * @param OrgAccountMobileVisibleInOtherOrgHeaders $headers OrgAccountMobileVisibleInOtherOrgHeaders
     * @param RuntimeOptions                           $runtime runtime options for this request RuntimeOptions
     *
     * @return OrgAccountMobileVisibleInOtherOrgResponse OrgAccountMobileVisibleInOtherOrgResponse
     */
    public function orgAccountMobileVisibleInOtherOrgWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->fields)) {
            $body['fields'] = $request->fields;
        }
        if (!Utils::isUnset($request->optUserId)) {
            $body['optUserId'] = $request->optUserId;
        }
        if (!Utils::isUnset($request->toCorpIds)) {
            $body['toCorpIds'] = $request->toCorpIds;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'OrgAccountMobileVisibleInOtherOrg',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccounts/mobiles/visibleInOtherOrg',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return OrgAccountMobileVisibleInOtherOrgResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 授权其他组织查看本组织的企业账号信息
     *  *
     * @param OrgAccountMobileVisibleInOtherOrgRequest $request OrgAccountMobileVisibleInOtherOrgRequest
     *
     * @return OrgAccountMobileVisibleInOtherOrgResponse OrgAccountMobileVisibleInOtherOrgResponse
     */
    public function orgAccountMobileVisibleInOtherOrg($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new OrgAccountMobileVisibleInOtherOrgHeaders([]);

        return $this->orgAccountMobileVisibleInOtherOrgWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新企业账号电话可见性
     *  *
     * @param OrgAccountMobileVisiblePermissonRequest $request OrgAccountMobileVisiblePermissonRequest
     * @param OrgAccountMobileVisiblePermissonHeaders $headers OrgAccountMobileVisiblePermissonHeaders
     * @param RuntimeOptions                          $runtime runtime options for this request RuntimeOptions
     *
     * @return OrgAccountMobileVisiblePermissonResponse OrgAccountMobileVisiblePermissonResponse
     */
    public function orgAccountMobileVisiblePermissonWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => $request->body,
        ]);
        $params = new Params([
            'action' => 'OrgAccountMobileVisiblePermisson',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccounts/mobiles/visiblePermissions',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return OrgAccountMobileVisiblePermissonResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新企业账号电话可见性
     *  *
     * @param OrgAccountMobileVisiblePermissonRequest $request OrgAccountMobileVisiblePermissonRequest
     *
     * @return OrgAccountMobileVisiblePermissonResponse OrgAccountMobileVisiblePermissonResponse
     */
    public function orgAccountMobileVisiblePermisson($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new OrgAccountMobileVisiblePermissonHeaders([]);

        return $this->orgAccountMobileVisiblePermissonWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 根据orgId获取企业信息
     *  *
     * @param OrgInfoRequest $tmpReq  OrgInfoRequest
     * @param OrgInfoHeaders $headers OrgInfoHeaders
     * @param RuntimeOptions $runtime runtime options for this request RuntimeOptions
     *
     * @return OrgInfoResponse OrgInfoResponse
     */
    public function orgInfoWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new OrgInfoShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->orgIds)) {
            $request->orgIdsShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->orgIds, 'orgIds', 'json');
        }
        $query = [];
        if (!Utils::isUnset($request->orgIdsShrink)) {
            $query['orgIds'] = $request->orgIdsShrink;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'OrgInfo',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/org/info',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return OrgInfoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据orgId获取企业信息
     *  *
     * @param OrgInfoRequest $request OrgInfoRequest
     *
     * @return OrgInfoResponse OrgInfoResponse
     */
    public function orgInfo($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new OrgInfoHeaders([]);

        return $this->orgInfoWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 给员工推送事件唤起核身组件
     *  *
     * @param PushVerifyEventRequest $request PushVerifyEventRequest
     * @param PushVerifyEventHeaders $headers PushVerifyEventHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return PushVerifyEventResponse PushVerifyEventResponse
     */
    public function pushVerifyEventWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->callerDeviceId)) {
            $body['callerDeviceId'] = $request->callerDeviceId;
        }
        if (!Utils::isUnset($request->factorCodeList)) {
            $body['factorCodeList'] = $request->factorCodeList;
        }
        if (!Utils::isUnset($request->state)) {
            $body['state'] = $request->state;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'PushVerifyEvent',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/verifyIdentities/verifyEvents/push',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return PushVerifyEventResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 给员工推送事件唤起核身组件
     *  *
     * @param PushVerifyEventRequest $request PushVerifyEventRequest
     *
     * @return PushVerifyEventResponse PushVerifyEventResponse
     */
    public function pushVerifyEvent($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new PushVerifyEventHeaders([]);

        return $this->pushVerifyEventWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询访客统计信息信息
     *  *
     * @param QueryCardVisitorStatisticDataRequest $request QueryCardVisitorStatisticDataRequest
     * @param QueryCardVisitorStatisticDataHeaders $headers QueryCardVisitorStatisticDataHeaders
     * @param RuntimeOptions                       $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryCardVisitorStatisticDataResponse QueryCardVisitorStatisticDataResponse
     */
    public function queryCardVisitorStatisticDataWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->unionId)) {
            $query['unionId'] = $request->unionId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryCardVisitorStatisticData',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/cards/visitors/statistics',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryCardVisitorStatisticDataResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询访客统计信息信息
     *  *
     * @param QueryCardVisitorStatisticDataRequest $request QueryCardVisitorStatisticDataRequest
     *
     * @return QueryCardVisitorStatisticDataResponse QueryCardVisitorStatisticDataResponse
     */
    public function queryCardVisitorStatisticData($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryCardVisitorStatisticDataHeaders([]);

        return $this->queryCardVisitorStatisticDataWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询企业模版的统计数据
     *  *
     * @param QueryCorpStatisticDataRequest $request QueryCorpStatisticDataRequest
     * @param QueryCorpStatisticDataHeaders $headers QueryCorpStatisticDataHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryCorpStatisticDataResponse QueryCorpStatisticDataResponse
     */
    public function queryCorpStatisticDataWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->endTime)) {
            $body['endTime'] = $request->endTime;
        }
        if (!Utils::isUnset($request->startTime)) {
            $body['startTime'] = $request->startTime;
        }
        if (!Utils::isUnset($request->templateIds)) {
            $body['templateIds'] = $request->templateIds;
        }
        if (!Utils::isUnset($request->unionId)) {
            $body['unionId'] = $request->unionId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'QueryCorpStatisticData',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/cards/templates/statistics/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryCorpStatisticDataResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询企业模版的统计数据
     *  *
     * @param QueryCorpStatisticDataRequest $request QueryCorpStatisticDataRequest
     *
     * @return QueryCorpStatisticDataResponse QueryCorpStatisticDataResponse
     */
    public function queryCorpStatisticData($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryCorpStatisticDataHeaders([]);

        return $this->queryCorpStatisticDataWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询企业用户名片统计数据
     *  *
     * @param QueryCorpUserStatisticRequest $request QueryCorpUserStatisticRequest
     * @param QueryCorpUserStatisticHeaders $headers QueryCorpUserStatisticHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryCorpUserStatisticResponse QueryCorpUserStatisticResponse
     */
    public function queryCorpUserStatisticWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->endTime)) {
            $body['endTime'] = $request->endTime;
        }
        if (!Utils::isUnset($request->maxResults)) {
            $body['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $body['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->startTime)) {
            $body['startTime'] = $request->startTime;
        }
        if (!Utils::isUnset($request->templateIds)) {
            $body['templateIds'] = $request->templateIds;
        }
        if (!Utils::isUnset($request->unionId)) {
            $body['unionId'] = $request->unionId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'QueryCorpUserStatistic',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/cards/users/statistics/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryCorpUserStatisticResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询企业用户名片统计数据
     *  *
     * @param QueryCorpUserStatisticRequest $request QueryCorpUserStatisticRequest
     *
     * @return QueryCorpUserStatisticResponse QueryCorpUserStatisticResponse
     */
    public function queryCorpUserStatistic($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryCorpUserStatisticHeaders([]);

        return $this->queryCorpUserStatisticWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询可管理资源的成员
     *  *
     * @param string                                $resourceId
     * @param QueryResourceManagementMembersRequest $request    QueryResourceManagementMembersRequest
     * @param QueryResourceManagementMembersHeaders $headers    QueryResourceManagementMembersHeaders
     * @param RuntimeOptions                        $runtime    runtime options for this request RuntimeOptions
     *
     * @return QueryResourceManagementMembersResponse QueryResourceManagementMembersResponse
     */
    public function queryResourceManagementMembersWithOptions($resourceId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'QueryResourceManagementMembers',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/resources/' . $resourceId . '/managementMembers',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return QueryResourceManagementMembersResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询可管理资源的成员
     *  *
     * @param string                                $resourceId
     * @param QueryResourceManagementMembersRequest $request    QueryResourceManagementMembersRequest
     *
     * @return QueryResourceManagementMembersResponse QueryResourceManagementMembersResponse
     */
    public function queryResourceManagementMembers($resourceId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryResourceManagementMembersHeaders([]);

        return $this->queryResourceManagementMembersWithOptions($resourceId, $request, $headers, $runtime);
    }

    /**
     * @summary 查询专属帐号状态
     *  *
     * @param QueryStatusRequest $request QueryStatusRequest
     * @param QueryStatusHeaders $headers QueryStatusHeaders
     * @param RuntimeOptions     $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryStatusResponse QueryStatusResponse
     */
    public function queryStatusWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->permissionCode)) {
            $query['permissionCode'] = $request->permissionCode;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryStatus',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccounts/status',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryStatusResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询专属帐号状态
     *  *
     * @param QueryStatusRequest $request QueryStatusRequest
     *
     * @return QueryStatusResponse QueryStatusResponse
     */
    public function queryStatus($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryStatusHeaders([]);

        return $this->queryStatusWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询用户可以管理的资源
     *  *
     * @param string                              $userId
     * @param QueryUserManagementResourcesRequest $request QueryUserManagementResourcesRequest
     * @param QueryUserManagementResourcesHeaders $headers QueryUserManagementResourcesHeaders
     * @param RuntimeOptions                      $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryUserManagementResourcesResponse QueryUserManagementResourcesResponse
     */
    public function queryUserManagementResourcesWithOptions($userId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'QueryUserManagementResources',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/users/' . $userId . '/managemementResources',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return QueryUserManagementResourcesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询用户可以管理的资源
     *  *
     * @param string                              $userId
     * @param QueryUserManagementResourcesRequest $request QueryUserManagementResourcesRequest
     *
     * @return QueryUserManagementResourcesResponse QueryUserManagementResourcesResponse
     */
    public function queryUserManagementResources($userId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryUserManagementResourcesHeaders([]);

        return $this->queryUserManagementResourcesWithOptions($userId, $request, $headers, $runtime);
    }

    /**
     * @summary 读取员工核身结果
     *  *
     * @param QueryVerifyResultRequest $request QueryVerifyResultRequest
     * @param QueryVerifyResultHeaders $headers QueryVerifyResultHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryVerifyResultResponse QueryVerifyResultResponse
     */
    public function queryVerifyResultWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->verifyId)) {
            $query['verifyId'] = $request->verifyId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryVerifyResult',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/verifyIdentities/verifyResults',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryVerifyResultResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 读取员工核身结果
     *  *
     * @param QueryVerifyResultRequest $request QueryVerifyResultRequest
     *
     * @return QueryVerifyResultResponse QueryVerifyResultResponse
     */
    public function queryVerifyResult($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryVerifyResultHeaders([]);

        return $this->queryVerifyResultWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 撤回已经发出的团队邀请
     *  *
     * @param RecallTeamInviteRequest $request RecallTeamInviteRequest
     * @param RecallTeamInviteHeaders $headers RecallTeamInviteHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return RecallTeamInviteResponse RecallTeamInviteResponse
     */
    public function recallTeamInviteWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->mobile)) {
            $query['mobile'] = $request->mobile;
        }
        if (!Utils::isUnset($request->optUserId)) {
            $query['optUserId'] = $request->optUserId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'RecallTeamInvite',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/invites/recall',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'none',
        ]);

        return RecallTeamInviteResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 撤回已经发出的团队邀请
     *  *
     * @param RecallTeamInviteRequest $request RecallTeamInviteRequest
     *
     * @return RecallTeamInviteResponse RecallTeamInviteResponse
     */
    public function recallTeamInvite($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new RecallTeamInviteHeaders([]);

        return $this->recallTeamInviteWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 搜索部门
     *  *
     * @param SearchDepartmentRequest $request SearchDepartmentRequest
     * @param SearchDepartmentHeaders $headers SearchDepartmentHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return SearchDepartmentResponse SearchDepartmentResponse
     */
    public function searchDepartmentWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->offset)) {
            $body['offset'] = $request->offset;
        }
        if (!Utils::isUnset($request->queryWord)) {
            $body['queryWord'] = $request->queryWord;
        }
        if (!Utils::isUnset($request->size)) {
            $body['size'] = $request->size;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'SearchDepartment',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/departments/search',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SearchDepartmentResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 搜索部门
     *  *
     * @param SearchDepartmentRequest $request SearchDepartmentRequest
     *
     * @return SearchDepartmentResponse SearchDepartmentResponse
     */
    public function searchDepartment($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SearchDepartmentHeaders([]);

        return $this->searchDepartmentWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 搜索用户
     *  *
     * @param SearchUserRequest $request SearchUserRequest
     * @param SearchUserHeaders $headers SearchUserHeaders
     * @param RuntimeOptions    $runtime runtime options for this request RuntimeOptions
     *
     * @return SearchUserResponse SearchUserResponse
     */
    public function searchUserWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->fullMatchField)) {
            $body['fullMatchField'] = $request->fullMatchField;
        }
        if (!Utils::isUnset($request->offset)) {
            $body['offset'] = $request->offset;
        }
        if (!Utils::isUnset($request->queryWord)) {
            $body['queryWord'] = $request->queryWord;
        }
        if (!Utils::isUnset($request->size)) {
            $body['size'] = $request->size;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'SearchUser',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/users/search',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SearchUserResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 搜索用户
     *  *
     * @param SearchUserRequest $request SearchUserRequest
     *
     * @return SearchUserResponse SearchUserResponse
     */
    public function searchUser($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SearchUserHeaders([]);

        return $this->searchUserWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 解除关联组织
     *  *
     * @param SeparateBranchOrgRequest $request SeparateBranchOrgRequest
     * @param SeparateBranchOrgHeaders $headers SeparateBranchOrgHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return SeparateBranchOrgResponse SeparateBranchOrgResponse
     */
    public function separateBranchOrgWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->attachDeptId)) {
            $body['attachDeptId'] = $request->attachDeptId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'SeparateBranchOrg',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/cooperateCorps/separate',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SeparateBranchOrgResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 解除关联组织
     *  *
     * @param SeparateBranchOrgRequest $request SeparateBranchOrgRequest
     *
     * @return SeparateBranchOrgResponse SeparateBranchOrgResponse
     */
    public function separateBranchOrg($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SeparateBranchOrgHeaders([]);

        return $this->separateBranchOrgWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 停用专属帐号
     *  *
     * @param SetDisableRequest $request SetDisableRequest
     * @param SetDisableHeaders $headers SetDisableHeaders
     * @param RuntimeOptions    $runtime runtime options for this request RuntimeOptions
     *
     * @return SetDisableResponse SetDisableResponse
     */
    public function setDisableWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->permissionCode)) {
            $body['permissionCode'] = $request->permissionCode;
        }
        if (!Utils::isUnset($request->reason)) {
            $body['reason'] = $request->reason;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'SetDisable',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccounts/disable',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SetDisableResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 停用专属帐号
     *  *
     * @param SetDisableRequest $request SetDisableRequest
     *
     * @return SetDisableResponse SetDisableResponse
     */
    public function setDisable($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SetDisableHeaders([]);

        return $this->setDisableWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 启用专属帐号
     *  *
     * @param SetEnableRequest $request SetEnableRequest
     * @param SetEnableHeaders $headers SetEnableHeaders
     * @param RuntimeOptions   $runtime runtime options for this request RuntimeOptions
     *
     * @return SetEnableResponse SetEnableResponse
     */
    public function setEnableWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->permissionCode)) {
            $body['permissionCode'] = $request->permissionCode;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'SetEnable',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccounts/enable',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SetEnableResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 启用专属帐号
     *  *
     * @param SetEnableRequest $request SetEnableRequest
     *
     * @return SetEnableResponse SetEnableResponse
     */
    public function setEnable($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SetEnableHeaders([]);

        return $this->setEnableWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 强制登出专属帐号
     *  *
     * @param SignOutRequest $request SignOutRequest
     * @param SignOutHeaders $headers SignOutHeaders
     * @param RuntimeOptions $runtime runtime options for this request RuntimeOptions
     *
     * @return SignOutResponse SignOutResponse
     */
    public function signOutWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->permissionCode)) {
            $body['permissionCode'] = $request->permissionCode;
        }
        if (!Utils::isUnset($request->reason)) {
            $body['reason'] = $request->reason;
        }
        if (!Utils::isUnset($request->reasonI18nForEmployee)) {
            $body['reasonI18nForEmployee'] = $request->reasonI18nForEmployee;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'SignOut',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccounts/signOut',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SignOutResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 强制登出专属帐号
     *  *
     * @param SignOutRequest $request SignOutRequest
     *
     * @return SignOutResponse SignOutResponse
     */
    public function signOut($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SignOutHeaders([]);

        return $this->signOutWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 根据用户名排序
     *  *
     * @param SortUserRequest $request SortUserRequest
     * @param SortUserHeaders $headers SortUserHeaders
     * @param RuntimeOptions  $runtime runtime options for this request RuntimeOptions
     *
     * @return SortUserResponse SortUserResponse
     */
    public function sortUserWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->sortType)) {
            $body['sortType'] = $request->sortType;
        }
        if (!Utils::isUnset($request->userIdList)) {
            $body['userIdList'] = $request->userIdList;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'SortUser',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/users/sort',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SortUserResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据用户名排序
     *  *
     * @param SortUserRequest $request SortUserRequest
     *
     * @return SortUserResponse SortUserResponse
     */
    public function sortUser($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SortUserHeaders([]);

        return $this->sortUserWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 提交资源转交
     *  *
     * @param SubmitHandoverResourceRequest $request SubmitHandoverResourceRequest
     * @param SubmitHandoverResourceHeaders $headers SubmitHandoverResourceHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return SubmitHandoverResourceResponse SubmitHandoverResourceResponse
     */
    public function submitHandoverResourceWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->tasks)) {
            $body['tasks'] = $request->tasks;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'SubmitHandoverResource',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/assets/submitHandoverResource',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SubmitHandoverResourceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 提交资源转交
     *  *
     * @param SubmitHandoverResourceRequest $request SubmitHandoverResourceRequest
     *
     * @return SubmitHandoverResourceResponse SubmitHandoverResourceResponse
     */
    public function submitHandoverResource($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SubmitHandoverResourceHeaders([]);

        return $this->submitHandoverResourceWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 人才标签：添加员工自定义标签
     *  *
     * @param TalentAddCustomTagRequest $request TalentAddCustomTagRequest
     * @param TalentAddCustomTagHeaders $headers TalentAddCustomTagHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return TalentAddCustomTagResponse TalentAddCustomTagResponse
     */
    public function talentAddCustomTagWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->sortOrder)) {
            $body['sortOrder'] = $request->sortOrder;
        }
        if (!Utils::isUnset($request->tagCode)) {
            $body['tagCode'] = $request->tagCode;
        }
        if (!Utils::isUnset($request->tagName)) {
            $body['tagName'] = $request->tagName;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'TalentAddCustomTag',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/talentTags/addCustomTag',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return TalentAddCustomTagResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 人才标签：添加员工自定义标签
     *  *
     * @param TalentAddCustomTagRequest $request TalentAddCustomTagRequest
     *
     * @return TalentAddCustomTagResponse TalentAddCustomTagResponse
     */
    public function talentAddCustomTag($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new TalentAddCustomTagHeaders([]);

        return $this->talentAddCustomTagWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 人才标签：添加员工客观标签
     *  *
     * @param TalentAddObjectiveTagRequest $request TalentAddObjectiveTagRequest
     * @param TalentAddObjectiveTagHeaders $headers TalentAddObjectiveTagHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return TalentAddObjectiveTagResponse TalentAddObjectiveTagResponse
     */
    public function talentAddObjectiveTagWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->sortOrder)) {
            $body['sortOrder'] = $request->sortOrder;
        }
        if (!Utils::isUnset($request->tagCode)) {
            $body['tagCode'] = $request->tagCode;
        }
        if (!Utils::isUnset($request->tagName)) {
            $body['tagName'] = $request->tagName;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'TalentAddObjectiveTag',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/talentTags/addObjectiveTag',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return TalentAddObjectiveTagResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 人才标签：添加员工客观标签
     *  *
     * @param TalentAddObjectiveTagRequest $request TalentAddObjectiveTagRequest
     *
     * @return TalentAddObjectiveTagResponse TalentAddObjectiveTagResponse
     */
    public function talentAddObjectiveTag($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new TalentAddObjectiveTagHeaders([]);

        return $this->talentAddObjectiveTagWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 人才标签：添加企业个性标签
     *  *
     * @param TalentAddPersonalityTagRequest $request TalentAddPersonalityTagRequest
     * @param TalentAddPersonalityTagHeaders $headers TalentAddPersonalityTagHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return TalentAddPersonalityTagResponse TalentAddPersonalityTagResponse
     */
    public function talentAddPersonalityTagWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->categoryCode)) {
            $body['categoryCode'] = $request->categoryCode;
        }
        if (!Utils::isUnset($request->categoryName)) {
            $body['categoryName'] = $request->categoryName;
        }
        if (!Utils::isUnset($request->categorySortOrder)) {
            $body['categorySortOrder'] = $request->categorySortOrder;
        }
        if (!Utils::isUnset($request->sortOrder)) {
            $body['sortOrder'] = $request->sortOrder;
        }
        if (!Utils::isUnset($request->tagCode)) {
            $body['tagCode'] = $request->tagCode;
        }
        if (!Utils::isUnset($request->tagName)) {
            $body['tagName'] = $request->tagName;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'TalentAddPersonalityTag',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/talentTags/addPersonalityTag',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return TalentAddPersonalityTagResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 人才标签：添加企业个性标签
     *  *
     * @param TalentAddPersonalityTagRequest $request TalentAddPersonalityTagRequest
     *
     * @return TalentAddPersonalityTagResponse TalentAddPersonalityTagResponse
     */
    public function talentAddPersonalityTag($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new TalentAddPersonalityTagHeaders([]);

        return $this->talentAddPersonalityTagWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 人才标签：删除员工自定义标签并清除所有点赞记录
     *  *
     * @param TalentDeleteCustomTagRequest $request TalentDeleteCustomTagRequest
     * @param TalentDeleteCustomTagHeaders $headers TalentDeleteCustomTagHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return TalentDeleteCustomTagResponse TalentDeleteCustomTagResponse
     */
    public function talentDeleteCustomTagWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->tagCode)) {
            $body['tagCode'] = $request->tagCode;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'TalentDeleteCustomTag',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/talentTags/deleteCustomTagWithClearLike',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return TalentDeleteCustomTagResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 人才标签：删除员工自定义标签并清除所有点赞记录
     *  *
     * @param TalentDeleteCustomTagRequest $request TalentDeleteCustomTagRequest
     *
     * @return TalentDeleteCustomTagResponse TalentDeleteCustomTagResponse
     */
    public function talentDeleteCustomTag($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new TalentDeleteCustomTagHeaders([]);

        return $this->talentDeleteCustomTagWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 人才标签：删除员工客观标签
     *  *
     * @param TalentDeleteObjectiveTagRequest $request TalentDeleteObjectiveTagRequest
     * @param TalentDeleteObjectiveTagHeaders $headers TalentDeleteObjectiveTagHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return TalentDeleteObjectiveTagResponse TalentDeleteObjectiveTagResponse
     */
    public function talentDeleteObjectiveTagWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->tagCode)) {
            $body['tagCode'] = $request->tagCode;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'TalentDeleteObjectiveTag',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/talentTags/deleteObjectiveTag',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return TalentDeleteObjectiveTagResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 人才标签：删除员工客观标签
     *  *
     * @param TalentDeleteObjectiveTagRequest $request TalentDeleteObjectiveTagRequest
     *
     * @return TalentDeleteObjectiveTagResponse TalentDeleteObjectiveTagResponse
     */
    public function talentDeleteObjectiveTag($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new TalentDeleteObjectiveTagHeaders([]);

        return $this->talentDeleteObjectiveTagWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 人才标签：删除企业个性标签
     *  *
     * @param TalentDeletePersonalityTagRequest $request TalentDeletePersonalityTagRequest
     * @param TalentDeletePersonalityTagHeaders $headers TalentDeletePersonalityTagHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return TalentDeletePersonalityTagResponse TalentDeletePersonalityTagResponse
     */
    public function talentDeletePersonalityTagWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->tagCode)) {
            $body['tagCode'] = $request->tagCode;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'TalentDeletePersonalityTag',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/talentTags/deletePersonalityTag',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return TalentDeletePersonalityTagResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 人才标签：删除企业个性标签
     *  *
     * @param TalentDeletePersonalityTagRequest $request TalentDeletePersonalityTagRequest
     *
     * @return TalentDeletePersonalityTagResponse TalentDeletePersonalityTagResponse
     */
    public function talentDeletePersonalityTag($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new TalentDeletePersonalityTagHeaders([]);

        return $this->talentDeletePersonalityTagWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 人才标签：点赞/取消点赞标签
     *  *
     * @param TalentLikeTagRequest $request TalentLikeTagRequest
     * @param TalentLikeTagHeaders $headers TalentLikeTagHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return TalentLikeTagResponse TalentLikeTagResponse
     */
    public function talentLikeTagWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->actionType)) {
            $body['actionType'] = $request->actionType;
        }
        if (!Utils::isUnset($request->operatorUserId)) {
            $body['operatorUserId'] = $request->operatorUserId;
        }
        if (!Utils::isUnset($request->tagCode)) {
            $body['tagCode'] = $request->tagCode;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'TalentLikeTag',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/talentTags/likeTag',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return TalentLikeTagResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 人才标签：点赞/取消点赞标签
     *  *
     * @param TalentLikeTagRequest $request TalentLikeTagRequest
     *
     * @return TalentLikeTagResponse TalentLikeTagResponse
     */
    public function talentLikeTag($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new TalentLikeTagHeaders([]);

        return $this->talentLikeTagWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 人才标签：查询员工自定义标签
     *  *
     * @param TalentQueryCustomTagRequest $request TalentQueryCustomTagRequest
     * @param TalentQueryCustomTagHeaders $headers TalentQueryCustomTagHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return TalentQueryCustomTagResponse TalentQueryCustomTagResponse
     */
    public function talentQueryCustomTagWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'TalentQueryCustomTag',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/talentTags/queryCustomTag',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return TalentQueryCustomTagResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 人才标签：查询员工自定义标签
     *  *
     * @param TalentQueryCustomTagRequest $request TalentQueryCustomTagRequest
     *
     * @return TalentQueryCustomTagResponse TalentQueryCustomTagResponse
     */
    public function talentQueryCustomTag($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new TalentQueryCustomTagHeaders([]);

        return $this->talentQueryCustomTagWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 人才标签：查询员工客观标签
     *  *
     * @param TalentQueryObjectiveTagRequest $request TalentQueryObjectiveTagRequest
     * @param TalentQueryObjectiveTagHeaders $headers TalentQueryObjectiveTagHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return TalentQueryObjectiveTagResponse TalentQueryObjectiveTagResponse
     */
    public function talentQueryObjectiveTagWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'TalentQueryObjectiveTag',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/talentTags/queryObjectiveTag',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return TalentQueryObjectiveTagResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 人才标签：查询员工客观标签
     *  *
     * @param TalentQueryObjectiveTagRequest $request TalentQueryObjectiveTagRequest
     *
     * @return TalentQueryObjectiveTagResponse TalentQueryObjectiveTagResponse
     */
    public function talentQueryObjectiveTag($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new TalentQueryObjectiveTagHeaders([]);

        return $this->talentQueryObjectiveTagWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 人才标签：查询企业个性标签
     *  *
     * @param TalentQueryPersonalityTagRequest $request TalentQueryPersonalityTagRequest
     * @param TalentQueryPersonalityTagHeaders $headers TalentQueryPersonalityTagHeaders
     * @param RuntimeOptions                   $runtime runtime options for this request RuntimeOptions
     *
     * @return TalentQueryPersonalityTagResponse TalentQueryPersonalityTagResponse
     */
    public function talentQueryPersonalityTagWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'TalentQueryPersonalityTag',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/talentTags/queryPersonalityTag',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return TalentQueryPersonalityTagResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 人才标签：查询企业个性标签
     *  *
     * @param TalentQueryPersonalityTagRequest $request TalentQueryPersonalityTagRequest
     *
     * @return TalentQueryPersonalityTagResponse TalentQueryPersonalityTagResponse
     */
    public function talentQueryPersonalityTag($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new TalentQueryPersonalityTagHeaders([]);

        return $this->talentQueryPersonalityTagWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 人才标签：分页查询指定标签的点赞记录
     *  *
     * @param TalentQueryTagLikeDetailListRequest $request TalentQueryTagLikeDetailListRequest
     * @param TalentQueryTagLikeDetailListHeaders $headers TalentQueryTagLikeDetailListHeaders
     * @param RuntimeOptions                      $runtime runtime options for this request RuntimeOptions
     *
     * @return TalentQueryTagLikeDetailListResponse TalentQueryTagLikeDetailListResponse
     */
    public function talentQueryTagLikeDetailListWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->cursor)) {
            $query['cursor'] = $request->cursor;
        }
        if (!Utils::isUnset($request->size)) {
            $query['size'] = $request->size;
        }
        if (!Utils::isUnset($request->tagCode)) {
            $query['tagCode'] = $request->tagCode;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'TalentQueryTagLikeDetailList',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/talentTags/queryTagLikeDetailList',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return TalentQueryTagLikeDetailListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 人才标签：分页查询指定标签的点赞记录
     *  *
     * @param TalentQueryTagLikeDetailListRequest $request TalentQueryTagLikeDetailListRequest
     *
     * @return TalentQueryTagLikeDetailListResponse TalentQueryTagLikeDetailListResponse
     */
    public function talentQueryTagLikeDetailList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new TalentQueryTagLikeDetailListHeaders([]);

        return $this->talentQueryTagLikeDetailListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 人才标签：查询点赞标签列表
     *  *
     * @param TalentQueryTagLikeListRequest $request TalentQueryTagLikeListRequest
     * @param TalentQueryTagLikeListHeaders $headers TalentQueryTagLikeListHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return TalentQueryTagLikeListResponse TalentQueryTagLikeListResponse
     */
    public function talentQueryTagLikeListWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorUserId)) {
            $query['operatorUserId'] = $request->operatorUserId;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'TalentQueryTagLikeList',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/talentTags/queryTagLikeList',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return TalentQueryTagLikeListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 人才标签：查询点赞标签列表
     *  *
     * @param TalentQueryTagLikeListRequest $request TalentQueryTagLikeListRequest
     *
     * @return TalentQueryTagLikeListResponse TalentQueryTagLikeListResponse
     */
    public function talentQueryTagLikeList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new TalentQueryTagLikeListHeaders([]);

        return $this->talentQueryTagLikeListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 普通帐号转换为专属帐号
     *  *
     * @param TransformToExclusiveAccountRequest $request TransformToExclusiveAccountRequest
     * @param TransformToExclusiveAccountHeaders $headers TransformToExclusiveAccountHeaders
     * @param RuntimeOptions                     $runtime runtime options for this request RuntimeOptions
     *
     * @return TransformToExclusiveAccountResponse TransformToExclusiveAccountResponse
     */
    public function transformToExclusiveAccountWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->idpDingTalk)) {
            $body['idpDingTalk'] = $request->idpDingTalk;
        }
        if (!Utils::isUnset($request->initPassword)) {
            $body['initPassword'] = $request->initPassword;
        }
        if (!Utils::isUnset($request->loginId)) {
            $body['loginId'] = $request->loginId;
        }
        if (!Utils::isUnset($request->transformType)) {
            $body['transformType'] = $request->transformType;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'TransformToExclusiveAccount',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccount/transformToExclusiveAccounts',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return TransformToExclusiveAccountResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 普通帐号转换为专属帐号
     *  *
     * @param TransformToExclusiveAccountRequest $request TransformToExclusiveAccountRequest
     *
     * @return TransformToExclusiveAccountResponse TransformToExclusiveAccountResponse
     */
    public function transformToExclusiveAccount($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new TransformToExclusiveAccountHeaders([]);

        return $this->transformToExclusiveAccountWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 企业账号转换为普通账号
     *  *
     * @param TransformToNormalAccountRequest $request TransformToNormalAccountRequest
     * @param TransformToNormalAccountHeaders $headers TransformToNormalAccountHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return TransformToNormalAccountResponse TransformToNormalAccountResponse
     */
    public function transformToNormalAccountWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'TransformToNormalAccount',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/orgAccounts/transformToNormalAccount',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return TransformToNormalAccountResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 企业账号转换为普通账号
     *  *
     * @param TransformToNormalAccountRequest $request TransformToNormalAccountRequest
     *
     * @return TransformToNormalAccountResponse TransformToNormalAccountResponse
     */
    public function transformToNormalAccount($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new TransformToNormalAccountHeaders([]);

        return $this->transformToNormalAccountWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 异步文件内容转译
     *  *
     * @param TranslateFileRequest $request TranslateFileRequest
     * @param TranslateFileHeaders $headers TranslateFileHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return TranslateFileResponse TranslateFileResponse
     */
    public function translateFileWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->medias)) {
            $body['medias'] = $request->medias;
        }
        if (!Utils::isUnset($request->outputFileName)) {
            $body['outputFileName'] = $request->outputFileName;
        }
        if (!Utils::isUnset($request->unionId)) {
            $body['unionId'] = $request->unionId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'TranslateFile',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/files/translate',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return TranslateFileResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 异步文件内容转译
     *  *
     * @param TranslateFileRequest $request TranslateFileRequest
     *
     * @return TranslateFileResponse TranslateFileResponse
     */
    public function translateFile($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new TranslateFileHeaders([]);

        return $this->translateFileWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 唯一查询用户名片
     *  *
     * @param UniqueQueryUserCardRequest $request UniqueQueryUserCardRequest
     * @param UniqueQueryUserCardHeaders $headers UniqueQueryUserCardHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return UniqueQueryUserCardResponse UniqueQueryUserCardResponse
     */
    public function uniqueQueryUserCardWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->templateId)) {
            $query['templateId'] = $request->templateId;
        }
        if (!Utils::isUnset($request->unionId)) {
            $query['unionId'] = $request->unionId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'UniqueQueryUserCard',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/uniques/cards',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UniqueQueryUserCardResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 唯一查询用户名片
     *  *
     * @param UniqueQueryUserCardRequest $request UniqueQueryUserCardRequest
     *
     * @return UniqueQueryUserCardResponse UniqueQueryUserCardResponse
     */
    public function uniqueQueryUserCard($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UniqueQueryUserCardHeaders([]);

        return $this->uniqueQueryUserCardWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新(分支/伙伴)在(集团/合作空间)的属性信息
     *  *
     * @param UpdateBranchAttributesInCooperateRequest $request UpdateBranchAttributesInCooperateRequest
     * @param UpdateBranchAttributesInCooperateHeaders $headers UpdateBranchAttributesInCooperateHeaders
     * @param RuntimeOptions                           $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateBranchAttributesInCooperateResponse UpdateBranchAttributesInCooperateResponse
     */
    public function updateBranchAttributesInCooperateWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => Utils::toArray($request->body),
        ]);
        $params = new Params([
            'action' => 'UpdateBranchAttributesInCooperate',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/cooperateCorps/branchAttributes',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return UpdateBranchAttributesInCooperateResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新(分支/伙伴)在(集团/合作空间)的属性信息
     *  *
     * @param UpdateBranchAttributesInCooperateRequest $request UpdateBranchAttributesInCooperateRequest
     *
     * @return UpdateBranchAttributesInCooperateResponse UpdateBranchAttributesInCooperateResponse
     */
    public function updateBranchAttributesInCooperate($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateBranchAttributesInCooperateHeaders([]);

        return $this->updateBranchAttributesInCooperateWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 设置(分支/伙伴)在(集团/合作空间)的可见范围
     *  *
     * @param UpdateBranchVisibleSettingInCooperateRequest $request UpdateBranchVisibleSettingInCooperateRequest
     * @param UpdateBranchVisibleSettingInCooperateHeaders $headers UpdateBranchVisibleSettingInCooperateHeaders
     * @param RuntimeOptions                               $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateBranchVisibleSettingInCooperateResponse UpdateBranchVisibleSettingInCooperateResponse
     */
    public function updateBranchVisibleSettingInCooperateWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => Utils::toArray($request->body),
        ]);
        $params = new Params([
            'action' => 'UpdateBranchVisibleSettingInCooperate',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/cooperateCorps/branchVisibleSettings',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'none',
        ]);

        return UpdateBranchVisibleSettingInCooperateResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 设置(分支/伙伴)在(集团/合作空间)的可见范围
     *  *
     * @param UpdateBranchVisibleSettingInCooperateRequest $request UpdateBranchVisibleSettingInCooperateRequest
     *
     * @return UpdateBranchVisibleSettingInCooperateResponse UpdateBranchVisibleSettingInCooperateResponse
     */
    public function updateBranchVisibleSettingInCooperate($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateBranchVisibleSettingInCooperateHeaders([]);

        return $this->updateBranchVisibleSettingInCooperateWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新通讯录组织架构隐藏设置
     *  *
     * @param string                                 $settingId
     * @param UpdateContactHideBySceneSettingRequest $request   UpdateContactHideBySceneSettingRequest
     * @param UpdateContactHideBySceneSettingHeaders $headers   UpdateContactHideBySceneSettingHeaders
     * @param RuntimeOptions                         $runtime   runtime options for this request RuntimeOptions
     *
     * @return UpdateContactHideBySceneSettingResponse UpdateContactHideBySceneSettingResponse
     */
    public function updateContactHideBySceneSettingWithOptions($settingId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->description)) {
            $body['description'] = $request->description;
        }
        if (!Utils::isUnset($request->excludeDeptIds)) {
            $body['excludeDeptIds'] = $request->excludeDeptIds;
        }
        if (!Utils::isUnset($request->excludeTagIds)) {
            $body['excludeTagIds'] = $request->excludeTagIds;
        }
        if (!Utils::isUnset($request->excludeUserIds)) {
            $body['excludeUserIds'] = $request->excludeUserIds;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->nodeListSceneConfig)) {
            $body['nodeListSceneConfig'] = $request->nodeListSceneConfig;
        }
        if (!Utils::isUnset($request->objectDeptIds)) {
            $body['objectDeptIds'] = $request->objectDeptIds;
        }
        if (!Utils::isUnset($request->objectTagIds)) {
            $body['objectTagIds'] = $request->objectTagIds;
        }
        if (!Utils::isUnset($request->objectUserIds)) {
            $body['objectUserIds'] = $request->objectUserIds;
        }
        if (!Utils::isUnset($request->profileSceneConfig)) {
            $body['profileSceneConfig'] = $request->profileSceneConfig;
        }
        if (!Utils::isUnset($request->searchSceneConfig)) {
            $body['searchSceneConfig'] = $request->searchSceneConfig;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'UpdateContactHideBySceneSetting',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/organizations/hides/settings/' . $settingId . '',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateContactHideBySceneSettingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新通讯录组织架构隐藏设置
     *  *
     * @param string                                 $settingId
     * @param UpdateContactHideBySceneSettingRequest $request   UpdateContactHideBySceneSettingRequest
     *
     * @return UpdateContactHideBySceneSettingResponse UpdateContactHideBySceneSettingResponse
     */
    public function updateContactHideBySceneSetting($settingId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateContactHideBySceneSettingHeaders([]);

        return $this->updateContactHideBySceneSettingWithOptions($settingId, $request, $headers, $runtime);
    }

    /**
     * @summary 更新通讯录隐藏设置
     *  *
     * @param UpdateContactHideSettingRequest $request UpdateContactHideSettingRequest
     * @param UpdateContactHideSettingHeaders $headers UpdateContactHideSettingHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateContactHideSettingResponse UpdateContactHideSettingResponse
     */
    public function updateContactHideSettingWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->active)) {
            $body['active'] = $request->active;
        }
        if (!Utils::isUnset($request->description)) {
            $body['description'] = $request->description;
        }
        if (!Utils::isUnset($request->excludeDeptIds)) {
            $body['excludeDeptIds'] = $request->excludeDeptIds;
        }
        if (!Utils::isUnset($request->excludeStaffIds)) {
            $body['excludeStaffIds'] = $request->excludeStaffIds;
        }
        if (!Utils::isUnset($request->excludeTagIds)) {
            $body['excludeTagIds'] = $request->excludeTagIds;
        }
        if (!Utils::isUnset($request->hideInSearch)) {
            $body['hideInSearch'] = $request->hideInSearch;
        }
        if (!Utils::isUnset($request->hideInUserProfile)) {
            $body['hideInUserProfile'] = $request->hideInUserProfile;
        }
        if (!Utils::isUnset($request->id)) {
            $body['id'] = $request->id;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->objectDeptIds)) {
            $body['objectDeptIds'] = $request->objectDeptIds;
        }
        if (!Utils::isUnset($request->objectStaffIds)) {
            $body['objectStaffIds'] = $request->objectStaffIds;
        }
        if (!Utils::isUnset($request->objectTagIds)) {
            $body['objectTagIds'] = $request->objectTagIds;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'UpdateContactHideSetting',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/contactHideSettings',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateContactHideSettingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新通讯录隐藏设置
     *  *
     * @param UpdateContactHideSettingRequest $request UpdateContactHideSettingRequest
     *
     * @return UpdateContactHideSettingResponse UpdateContactHideSettingResponse
     */
    public function updateContactHideSetting($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateContactHideSettingHeaders([]);

        return $this->updateContactHideSettingWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 新增或修改限制查看通讯录设置
     *  *
     * @param UpdateContactRestrictSettingRequest $request UpdateContactRestrictSettingRequest
     * @param UpdateContactRestrictSettingHeaders $headers UpdateContactRestrictSettingHeaders
     * @param RuntimeOptions                      $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateContactRestrictSettingResponse UpdateContactRestrictSettingResponse
     */
    public function updateContactRestrictSettingWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->active)) {
            $body['active'] = $request->active;
        }
        if (!Utils::isUnset($request->description)) {
            $body['description'] = $request->description;
        }
        if (!Utils::isUnset($request->excludeDeptIds)) {
            $body['excludeDeptIds'] = $request->excludeDeptIds;
        }
        if (!Utils::isUnset($request->excludeTagIds)) {
            $body['excludeTagIds'] = $request->excludeTagIds;
        }
        if (!Utils::isUnset($request->excludeUserIds)) {
            $body['excludeUserIds'] = $request->excludeUserIds;
        }
        if (!Utils::isUnset($request->id)) {
            $body['id'] = $request->id;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->restrictInSearch)) {
            $body['restrictInSearch'] = $request->restrictInSearch;
        }
        if (!Utils::isUnset($request->restrictInUserProfile)) {
            $body['restrictInUserProfile'] = $request->restrictInUserProfile;
        }
        if (!Utils::isUnset($request->subjectDeptIds)) {
            $body['subjectDeptIds'] = $request->subjectDeptIds;
        }
        if (!Utils::isUnset($request->subjectTagIds)) {
            $body['subjectTagIds'] = $request->subjectTagIds;
        }
        if (!Utils::isUnset($request->subjectUserIds)) {
            $body['subjectUserIds'] = $request->subjectUserIds;
        }
        if (!Utils::isUnset($request->type)) {
            $body['type'] = $request->type;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'UpdateContactRestrictSetting',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/restrictions/settings',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateContactRestrictSettingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 新增或修改限制查看通讯录设置
     *  *
     * @param UpdateContactRestrictSettingRequest $request UpdateContactRestrictSettingRequest
     *
     * @return UpdateContactRestrictSettingResponse UpdateContactRestrictSettingResponse
     */
    public function updateContactRestrictSetting($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateContactRestrictSettingHeaders([]);

        return $this->updateContactRestrictSettingWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 通讯录可见性部门设置子部门设置优先
     *  *
     * @param UpdateDeptSettngTailFirstRequest $request UpdateDeptSettngTailFirstRequest
     * @param UpdateDeptSettngTailFirstHeaders $headers UpdateDeptSettngTailFirstHeaders
     * @param RuntimeOptions                   $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateDeptSettngTailFirstResponse UpdateDeptSettngTailFirstResponse
     */
    public function updateDeptSettngTailFirstWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->enable)) {
            $body['enable'] = $request->enable;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'UpdateDeptSettngTailFirst',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/depts/settings/priorities',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'formData',
            'bodyType' => 'json',
        ]);

        return UpdateDeptSettngTailFirstResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 通讯录可见性部门设置子部门设置优先
     *  *
     * @param UpdateDeptSettngTailFirstRequest $request UpdateDeptSettngTailFirstRequest
     *
     * @return UpdateDeptSettngTailFirstResponse UpdateDeptSettngTailFirstResponse
     */
    public function updateDeptSettngTailFirst($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateDeptSettngTailFirstHeaders([]);

        return $this->updateDeptSettngTailFirstWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新企业员工属性字段可见性设置
     *  *
     * @param UpdateEmpAttrbuteVisibilitySettingRequest $request UpdateEmpAttrbuteVisibilitySettingRequest
     * @param UpdateEmpAttrbuteVisibilitySettingHeaders $headers UpdateEmpAttrbuteVisibilitySettingHeaders
     * @param RuntimeOptions                            $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateEmpAttrbuteVisibilitySettingResponse UpdateEmpAttrbuteVisibilitySettingResponse
     */
    public function updateEmpAttrbuteVisibilitySettingWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->active)) {
            $body['active'] = $request->active;
        }
        if (!Utils::isUnset($request->description)) {
            $body['description'] = $request->description;
        }
        if (!Utils::isUnset($request->excludeDeptIds)) {
            $body['excludeDeptIds'] = $request->excludeDeptIds;
        }
        if (!Utils::isUnset($request->excludeStaffIds)) {
            $body['excludeStaffIds'] = $request->excludeStaffIds;
        }
        if (!Utils::isUnset($request->excludeTagIds)) {
            $body['excludeTagIds'] = $request->excludeTagIds;
        }
        if (!Utils::isUnset($request->hideFields)) {
            $body['hideFields'] = $request->hideFields;
        }
        if (!Utils::isUnset($request->id)) {
            $body['id'] = $request->id;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->objectDeptIds)) {
            $body['objectDeptIds'] = $request->objectDeptIds;
        }
        if (!Utils::isUnset($request->objectStaffIds)) {
            $body['objectStaffIds'] = $request->objectStaffIds;
        }
        if (!Utils::isUnset($request->objectTagIds)) {
            $body['objectTagIds'] = $request->objectTagIds;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'UpdateEmpAttrbuteVisibilitySetting',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/staffAttributes/visibilitySettings',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateEmpAttrbuteVisibilitySettingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新企业员工属性字段可见性设置
     *  *
     * @param UpdateEmpAttrbuteVisibilitySettingRequest $request UpdateEmpAttrbuteVisibilitySettingRequest
     *
     * @return UpdateEmpAttrbuteVisibilitySettingResponse UpdateEmpAttrbuteVisibilitySettingResponse
     */
    public function updateEmpAttrbuteVisibilitySetting($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateEmpAttrbuteVisibilitySettingHeaders([]);

        return $this->updateEmpAttrbuteVisibilitySettingWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新员工属性分场景隐藏设置
     *  *
     * @param string                                      $settingId
     * @param UpdateEmpAttributeHideBySceneSettingRequest $request   UpdateEmpAttributeHideBySceneSettingRequest
     * @param UpdateEmpAttributeHideBySceneSettingHeaders $headers   UpdateEmpAttributeHideBySceneSettingHeaders
     * @param RuntimeOptions                              $runtime   runtime options for this request RuntimeOptions
     *
     * @return UpdateEmpAttributeHideBySceneSettingResponse UpdateEmpAttributeHideBySceneSettingResponse
     */
    public function updateEmpAttributeHideBySceneSettingWithOptions($settingId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->chatSubtitleConfig)) {
            $body['chatSubtitleConfig'] = $request->chatSubtitleConfig;
        }
        if (!Utils::isUnset($request->description)) {
            $body['description'] = $request->description;
        }
        if (!Utils::isUnset($request->excludeDeptIds)) {
            $body['excludeDeptIds'] = $request->excludeDeptIds;
        }
        if (!Utils::isUnset($request->excludeTagIds)) {
            $body['excludeTagIds'] = $request->excludeTagIds;
        }
        if (!Utils::isUnset($request->excludeUserIds)) {
            $body['excludeUserIds'] = $request->excludeUserIds;
        }
        if (!Utils::isUnset($request->hideFields)) {
            $body['hideFields'] = $request->hideFields;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->objectDeptIds)) {
            $body['objectDeptIds'] = $request->objectDeptIds;
        }
        if (!Utils::isUnset($request->objectTagIds)) {
            $body['objectTagIds'] = $request->objectTagIds;
        }
        if (!Utils::isUnset($request->objectUserIds)) {
            $body['objectUserIds'] = $request->objectUserIds;
        }
        if (!Utils::isUnset($request->profileSceneConfig)) {
            $body['profileSceneConfig'] = $request->profileSceneConfig;
        }
        if (!Utils::isUnset($request->searchSceneConfig)) {
            $body['searchSceneConfig'] = $request->searchSceneConfig;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'UpdateEmpAttributeHideBySceneSetting',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/empAttributes/hides/settings/' . $settingId . '',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateEmpAttributeHideBySceneSettingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新员工属性分场景隐藏设置
     *  *
     * @param string                                      $settingId
     * @param UpdateEmpAttributeHideBySceneSettingRequest $request   UpdateEmpAttributeHideBySceneSettingRequest
     *
     * @return UpdateEmpAttributeHideBySceneSettingResponse UpdateEmpAttributeHideBySceneSettingResponse
     */
    public function updateEmpAttributeHideBySceneSetting($settingId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateEmpAttributeHideBySceneSettingHeaders([]);

        return $this->updateEmpAttributeHideBySceneSettingWithOptions($settingId, $request, $headers, $runtime);
    }

    /**
     * @summary 更新管理组
     *  *
     * @param string                       $groupId
     * @param UpdateManagementGroupRequest $request UpdateManagementGroupRequest
     * @param UpdateManagementGroupHeaders $headers UpdateManagementGroupHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateManagementGroupResponse UpdateManagementGroupResponse
     */
    public function updateManagementGroupWithOptions($groupId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->groupName)) {
            $body['groupName'] = $request->groupName;
        }
        if (!Utils::isUnset($request->members)) {
            $body['members'] = $request->members;
        }
        if (!Utils::isUnset($request->resourceIds)) {
            $body['resourceIds'] = $request->resourceIds;
        }
        if (!Utils::isUnset($request->scope)) {
            $body['scope'] = $request->scope;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'UpdateManagementGroup',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/managementGroups/' . $groupId . '',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return UpdateManagementGroupResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新管理组
     *  *
     * @param string                       $groupId
     * @param UpdateManagementGroupRequest $request UpdateManagementGroupRequest
     *
     * @return UpdateManagementGroupResponse UpdateManagementGroupResponse
     */
    public function updateManagementGroup($groupId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateManagementGroupHeaders([]);

        return $this->updateManagementGroupWithOptions($groupId, $request, $headers, $runtime);
    }

    /**
     * @summary 设置高管模式
     *  *
     * @param UpdateSeniorSettingRequest $request UpdateSeniorSettingRequest
     * @param UpdateSeniorSettingHeaders $headers UpdateSeniorSettingHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateSeniorSettingResponse UpdateSeniorSettingResponse
     */
    public function updateSeniorSettingWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->open)) {
            $body['open'] = $request->open;
        }
        if (!Utils::isUnset($request->permitDeptIds)) {
            $body['permitDeptIds'] = $request->permitDeptIds;
        }
        if (!Utils::isUnset($request->permitStaffIds)) {
            $body['permitStaffIds'] = $request->permitStaffIds;
        }
        if (!Utils::isUnset($request->permitTagIds)) {
            $body['permitTagIds'] = $request->permitTagIds;
        }
        if (!Utils::isUnset($request->protectScenes)) {
            $body['protectScenes'] = $request->protectScenes;
        }
        if (!Utils::isUnset($request->seniorStaffId)) {
            $body['seniorStaffId'] = $request->seniorStaffId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'UpdateSeniorSetting',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/seniorSettings',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'none',
        ]);

        return UpdateSeniorSettingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 设置高管模式
     *  *
     * @param UpdateSeniorSettingRequest $request UpdateSeniorSettingRequest
     *
     * @return UpdateSeniorSettingResponse UpdateSeniorSettingResponse
     */
    public function updateSeniorSetting($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateSeniorSettingHeaders([]);

        return $this->updateSeniorSettingWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 三方通过该接口更新个人履历的审核状态
     *  *
     * @param UpdateTitleAuditStatusRequest $request UpdateTitleAuditStatusRequest
     * @param UpdateTitleAuditStatusHeaders $headers UpdateTitleAuditStatusHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateTitleAuditStatusResponse UpdateTitleAuditStatusResponse
     */
    public function updateTitleAuditStatusWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->authStatus)) {
            $body['authStatus'] = $request->authStatus;
        }
        if (!Utils::isUnset($request->educationLevel)) {
            $body['educationLevel'] = $request->educationLevel;
        }
        if (!Utils::isUnset($request->extension)) {
            $body['extension'] = $request->extension;
        }
        if (!Utils::isUnset($request->major)) {
            $body['major'] = $request->major;
        }
        if (!Utils::isUnset($request->position)) {
            $body['position'] = $request->position;
        }
        if (!Utils::isUnset($request->reasonCode)) {
            $body['reasonCode'] = $request->reasonCode;
        }
        if (!Utils::isUnset($request->reasonMsg)) {
            $body['reasonMsg'] = $request->reasonMsg;
        }
        if (!Utils::isUnset($request->school)) {
            $body['school'] = $request->school;
        }
        if (!Utils::isUnset($request->type)) {
            $body['type'] = $request->type;
        }
        if (!Utils::isUnset($request->unionId)) {
            $body['unionId'] = $request->unionId;
        }
        if (!Utils::isUnset($request->uuid)) {
            $body['uuid'] = $request->uuid;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'UpdateTitleAuditStatus',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/userTitles/auditStatuses',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateTitleAuditStatusResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 三方通过该接口更新个人履历的审核状态
     *  *
     * @param UpdateTitleAuditStatusRequest $request UpdateTitleAuditStatusRequest
     *
     * @return UpdateTitleAuditStatusResponse UpdateTitleAuditStatusResponse
     */
    public function updateTitleAuditStatus($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateTitleAuditStatusHeaders([]);

        return $this->updateTitleAuditStatusWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新员工自定义字段
     *  *
     * @param UpdateUserCustomFieldsRequest $request UpdateUserCustomFieldsRequest
     * @param UpdateUserCustomFieldsHeaders $headers UpdateUserCustomFieldsHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateUserCustomFieldsResponse UpdateUserCustomFieldsResponse
     */
    public function updateUserCustomFieldsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->extAttrs)) {
            $body['extAttrs'] = $request->extAttrs;
        }
        if (!Utils::isUnset($request->extAttrsUpdateMode)) {
            $body['extAttrsUpdateMode'] = $request->extAttrsUpdateMode;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'UpdateUserCustomFields',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/users/customFields/update',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateUserCustomFieldsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新员工自定义字段
     *  *
     * @param UpdateUserCustomFieldsRequest $request UpdateUserCustomFieldsRequest
     *
     * @return UpdateUserCustomFieldsResponse UpdateUserCustomFieldsResponse
     */
    public function updateUserCustomFields($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateUserCustomFieldsHeaders([]);

        return $this->updateUserCustomFieldsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新用户个人状态
     *  *
     * @param string                   $userId
     * @param UpdateUserOwnnessRequest $request UpdateUserOwnnessRequest
     * @param UpdateUserOwnnessHeaders $headers UpdateUserOwnnessHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateUserOwnnessResponse UpdateUserOwnnessResponse
     */
    public function updateUserOwnnessWithOptions($userId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->deletedFlag)) {
            $body['deletedFlag'] = $request->deletedFlag;
        }
        if (!Utils::isUnset($request->endTime)) {
            $body['endTime'] = $request->endTime;
        }
        if (!Utils::isUnset($request->id)) {
            $body['id'] = $request->id;
        }
        if (!Utils::isUnset($request->ownenssType)) {
            $body['ownenssType'] = $request->ownenssType;
        }
        if (!Utils::isUnset($request->startTime)) {
            $body['startTime'] = $request->startTime;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'UpdateUserOwnness',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/user/' . $userId . '/ownness',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateUserOwnnessResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新用户个人状态
     *  *
     * @param string                   $userId
     * @param UpdateUserOwnnessRequest $request UpdateUserOwnnessRequest
     *
     * @return UpdateUserOwnnessResponse UpdateUserOwnnessResponse
     */
    public function updateUserOwnness($userId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateUserOwnnessHeaders([]);

        return $this->updateUserOwnnessWithOptions($userId, $request, $headers, $runtime);
    }

    /**
     * @summary 批量添加静态用户组成员
     *  *
     * @param UserGroupAddStaticGroupMembersRequest $request UserGroupAddStaticGroupMembersRequest
     * @param UserGroupAddStaticGroupMembersHeaders $headers UserGroupAddStaticGroupMembersHeaders
     * @param RuntimeOptions                        $runtime runtime options for this request RuntimeOptions
     *
     * @return UserGroupAddStaticGroupMembersResponse UserGroupAddStaticGroupMembersResponse
     */
    public function userGroupAddStaticGroupMembersWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->groupCode)) {
            $body['groupCode'] = $request->groupCode;
        }
        if (!Utils::isUnset($request->userIds)) {
            $body['userIds'] = $request->userIds;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'UserGroupAddStaticGroupMembers',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/userGroups/addStaticGroupMembers',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UserGroupAddStaticGroupMembersResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量添加静态用户组成员
     *  *
     * @param UserGroupAddStaticGroupMembersRequest $request UserGroupAddStaticGroupMembersRequest
     *
     * @return UserGroupAddStaticGroupMembersResponse UserGroupAddStaticGroupMembersResponse
     */
    public function userGroupAddStaticGroupMembers($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UserGroupAddStaticGroupMembersHeaders([]);

        return $this->userGroupAddStaticGroupMembersWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量删除静态用户组成员
     *  *
     * @param UserGroupRemoveStaticGroupMembersRequest $request UserGroupRemoveStaticGroupMembersRequest
     * @param UserGroupRemoveStaticGroupMembersHeaders $headers UserGroupRemoveStaticGroupMembersHeaders
     * @param RuntimeOptions                           $runtime runtime options for this request RuntimeOptions
     *
     * @return UserGroupRemoveStaticGroupMembersResponse UserGroupRemoveStaticGroupMembersResponse
     */
    public function userGroupRemoveStaticGroupMembersWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->groupCode)) {
            $body['groupCode'] = $request->groupCode;
        }
        if (!Utils::isUnset($request->userIds)) {
            $body['userIds'] = $request->userIds;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'UserGroupRemoveStaticGroupMembers',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/userGroups/removeStaticGroupMembers',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UserGroupRemoveStaticGroupMembersResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量删除静态用户组成员
     *  *
     * @param UserGroupRemoveStaticGroupMembersRequest $request UserGroupRemoveStaticGroupMembersRequest
     *
     * @return UserGroupRemoveStaticGroupMembersResponse UserGroupRemoveStaticGroupMembersResponse
     */
    public function userGroupRemoveStaticGroupMembers($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UserGroupRemoveStaticGroupMembersHeaders([]);

        return $this->userGroupRemoveStaticGroupMembersWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 用户个人信息接口
     *  *
     * @param UserProfileRequest $tmpReq  UserProfileRequest
     * @param UserProfileHeaders $headers UserProfileHeaders
     * @param RuntimeOptions     $runtime runtime options for this request RuntimeOptions
     *
     * @return UserProfileResponse UserProfileResponse
     */
    public function userProfileWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new UserProfileShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->uids)) {
            $request->uidsShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->uids, 'uids', 'json');
        }
        $query = [];
        if (!Utils::isUnset($request->uidsShrink)) {
            $query['uids'] = $request->uidsShrink;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'UserProfile',
            'version' => 'contact_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contact/user/profile',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UserProfileResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 用户个人信息接口
     *  *
     * @param UserProfileRequest $request UserProfileRequest
     *
     * @return UserProfileResponse UserProfileResponse
     */
    public function userProfile($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UserProfileHeaders([]);

        return $this->userProfileWithOptions($request, $headers, $runtime);
    }
}
