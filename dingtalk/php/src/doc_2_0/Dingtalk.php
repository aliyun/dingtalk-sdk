<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vdoc_2_0;

use AlibabaCloud\OpenApiUtil\OpenApiUtilClient;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\BatchCreateTeamHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\BatchCreateTeamRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\BatchCreateTeamResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\BatchDeleteRecentsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\BatchDeleteRecentsRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\BatchDeleteRecentsResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CategoriesTemplatesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CategoriesTemplatesRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CategoriesTemplatesResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CategoryTemplatesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CategoryTemplatesRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CategoryTemplatesResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CopyDentryHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CopyDentryRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CopyDentryResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CopyDocHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CopyDocRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CopyDocResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CopyDocWithAppAuthHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CopyDocWithAppAuthRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CopyDocWithAppAuthResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CopyWorkspaceAsyncHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CopyWorkspaceAsyncRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CopyWorkspaceAsyncResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CopyWorkspaceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CopyWorkspaceRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CopyWorkspaceResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CreateDentryHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CreateDentryRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CreateDentryResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CreateShortcutAPIHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CreateShortcutAPIRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CreateShortcutAPIResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CreateShortcutForMigrateHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CreateShortcutForMigrateRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CreateShortcutForMigrateResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CreateShortcutHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CreateShortcutRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CreateShortcutResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CreateSpaceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CreateSpaceRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CreateSpaceResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CreateTeamHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CreateTeamRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CreateTeamResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CrossOrgMigrateHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CrossOrgMigrateRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\CrossOrgMigrateResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\DeleteTeamHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\DeleteTeamRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\DeleteTeamResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\DocContentHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\DocContentRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\DocContentResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\DocExportByDelegatedPermissionHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\DocExportByDelegatedPermissionRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\DocExportByDelegatedPermissionResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\DocUpdateContentWithDelegatedPermissionHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\DocUpdateContentWithDelegatedPermissionRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\DocUpdateContentWithDelegatedPermissionResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ExportDocHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ExportDocRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ExportDocResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetDentryIdByUuidHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetDentryIdByUuidRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetDentryIdByUuidResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetDocContentForELMHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetDocContentForELMRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetDocContentForELMResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetDocContentHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetDocContentRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetDocContentResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetMySpaceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetMySpaceRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetMySpaceResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetOrgOrWebOpenDocContentHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetOrgOrWebOpenDocContentRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetOrgOrWebOpenDocContentResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetSchemaHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetSchemaRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetSchemaResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetSpaceDirectoriesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetSpaceDirectoriesRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetSpaceDirectoriesResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetStarInfoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetStarInfoRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetStarInfoResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetTaskInfoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetTaskInfoRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetTaskInfoResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetTeamHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetTeamRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetTeamResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetTotalNumberOfDentriesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetTotalNumberOfDentriesRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetTotalNumberOfDentriesResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetTotalNumberOfSpacesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetTotalNumberOfSpacesRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetTotalNumberOfSpacesResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetUserInfoByOpenTokenHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetUserInfoByOpenTokenRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetUserInfoByOpenTokenResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetUuidByDentryIdHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetUuidByDentryIdRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetUuidByDentryIdResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetUuidByIdOrUrlHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetUuidByIdOrUrlRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetUuidByIdOrUrlResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetWorkspacePermissionScopesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetWorkspacePermissionScopesRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\GetWorkspacePermissionScopesResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\HandoverTeamWithoutAuthHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\HandoverTeamWithoutAuthRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\HandoverTeamWithoutAuthResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\HandoveryWorkspaceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\HandoveryWorkspaceRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\HandoveryWorkspaceResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListFeedsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListFeedsRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListFeedsResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListHotDocsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListHotDocsRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListHotDocsResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListOrgOuterMembersHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListOrgOuterMembersRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListOrgOuterMembersResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListOrgOuterMembersShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListPinSpacesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListPinSpacesRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListPinSpacesResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListRecentsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListRecentsRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListRecentsResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListRelatedSpaceTeamsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListRelatedSpaceTeamsRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListRelatedSpaceTeamsResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListRelatedTeamsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListRelatedTeamsRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListRelatedTeamsResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListSpaceSectionsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListSpaceSectionsRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListSpaceSectionsResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListStarsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListStarsRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListStarsResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListTeamMembersHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListTeamMembersRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ListTeamMembersResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\LockDocByDelegatedPermissionHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\LockDocByDelegatedPermissionRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\LockDocByDelegatedPermissionResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\LockDocHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\LockDocRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\LockDocResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\MarkStarHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\MarkStarRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\MarkStarResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\MoveDentryHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\MoveDentryRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\MoveDentryResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\PinSpaceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\PinSpaceRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\PinSpaceResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryDentryHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryDentryRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryDentryResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryDocContentHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryDocContentRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryDocContentResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryExportTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryExportTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryExportTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryGetContentJobHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryGetContentJobRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryGetContentJobResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryItemByUrlHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryItemByUrlRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryItemByUrlResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryMineSpaceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryMineSpaceRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryMineSpaceResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryRecentListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryRecentListRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QueryRecentListResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QuerySpaceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QuerySpaceRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\QuerySpaceResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\RelatedSpacesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\RelatedSpacesRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\RelatedSpacesResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\RemoveTeamMembersHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\RemoveTeamMembersRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\RemoveTeamMembersResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\RenameDentryHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\RenameDentryRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\RenameDentryResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\SaveTeamMembersHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\SaveTeamMembersRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\SaveTeamMembersResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\SearchHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\SearchRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\SearchResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\SearchTemplatesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\SearchTemplatesRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\SearchTemplatesResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ShareUrlHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ShareUrlRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\ShareUrlResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\SubmitExportJobHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\SubmitExportJobRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\SubmitExportJobResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\SubmitGetContentJobHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\SubmitGetContentJobRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\SubmitGetContentJobResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\TeamTemplatesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\TeamTemplatesRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\TeamTemplatesResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\TemplateCategoriesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\TemplateCategoriesRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\TemplateCategoriesResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\UnlockDocByDelegatedPermissionHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\UnlockDocByDelegatedPermissionRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\UnlockDocByDelegatedPermissionResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\UnlockDocHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\UnlockDocRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\UnlockDocResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\UnmarkStarHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\UnmarkStarRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\UnmarkStarResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\UnpinSpaceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\UnpinSpaceRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\UnpinSpaceResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\UpdateTeamHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\UpdateTeamRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\UpdateTeamResponse;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\UserTemplatesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\UserTemplatesRequest;
use AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models\UserTemplatesResponse;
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
     * @summary 批量创建小组
     *  *
     * @param BatchCreateTeamRequest $request BatchCreateTeamRequest
     * @param BatchCreateTeamHeaders $headers BatchCreateTeamHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchCreateTeamResponse BatchCreateTeamResponse
     */
    public function batchCreateTeamWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        $body = [];
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'BatchCreateTeam',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/teams/batch',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchCreateTeamResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量创建小组
     *  *
     * @param BatchCreateTeamRequest $request BatchCreateTeamRequest
     *
     * @return BatchCreateTeamResponse BatchCreateTeamResponse
     */
    public function batchCreateTeam($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchCreateTeamHeaders([]);

        return $this->batchCreateTeamWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量删除文档最近记录
     *  *
     * @param BatchDeleteRecentsRequest $request BatchDeleteRecentsRequest
     * @param BatchDeleteRecentsHeaders $headers BatchDeleteRecentsHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchDeleteRecentsResponse BatchDeleteRecentsResponse
     */
    public function batchDeleteRecentsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        $body = [];
        if (!Utils::isUnset($request->dentryUuids)) {
            $body['dentryUuids'] = $request->dentryUuids;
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
            'action' => 'BatchDeleteRecents',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/dentries/recentRecords/batchRemove',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchDeleteRecentsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量删除文档最近记录
     *  *
     * @param BatchDeleteRecentsRequest $request BatchDeleteRecentsRequest
     *
     * @return BatchDeleteRecentsResponse BatchDeleteRecentsResponse
     */
    public function batchDeleteRecents($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchDeleteRecentsHeaders([]);

        return $this->batchDeleteRecentsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 按分类列表查询模板列表
     *  *
     * @param CategoriesTemplatesRequest $request CategoriesTemplatesRequest
     * @param CategoriesTemplatesHeaders $headers CategoriesTemplatesHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return CategoriesTemplatesResponse CategoriesTemplatesResponse
     */
    public function categoriesTemplatesWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        $body = [];
        if (!Utils::isUnset($request->option)) {
            $body['option'] = $request->option;
        }
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'CategoriesTemplates',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/categoryLists/templates/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CategoriesTemplatesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 按分类列表查询模板列表
     *  *
     * @param CategoriesTemplatesRequest $request CategoriesTemplatesRequest
     *
     * @return CategoriesTemplatesResponse CategoriesTemplatesResponse
     */
    public function categoriesTemplates($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CategoriesTemplatesHeaders([]);

        return $this->categoriesTemplatesWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 按分类查询模板列表
     *  *
     * @param CategoryTemplatesRequest $request CategoryTemplatesRequest
     * @param CategoryTemplatesHeaders $headers CategoryTemplatesHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return CategoryTemplatesResponse CategoryTemplatesResponse
     */
    public function categoryTemplatesWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        $body = [];
        if (!Utils::isUnset($request->option)) {
            $body['option'] = $request->option;
        }
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'CategoryTemplates',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/categories/templates/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CategoryTemplatesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 按分类查询模板列表
     *  *
     * @param CategoryTemplatesRequest $request CategoryTemplatesRequest
     *
     * @return CategoryTemplatesResponse CategoryTemplatesResponse
     */
    public function categoryTemplates($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CategoryTemplatesHeaders([]);

        return $this->categoryTemplatesWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 拷贝知识库节点
     *  *
     * @param string            $spaceId
     * @param string            $dentryId
     * @param CopyDentryRequest $request  CopyDentryRequest
     * @param CopyDentryHeaders $headers  CopyDentryHeaders
     * @param RuntimeOptions    $runtime  runtime options for this request RuntimeOptions
     *
     * @return CopyDentryResponse CopyDentryResponse
     */
    public function copyDentryWithOptions($spaceId, $dentryId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $body['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->targetSpaceId)) {
            $body['targetSpaceId'] = $request->targetSpaceId;
        }
        if (!Utils::isUnset($request->toNextDentryId)) {
            $body['toNextDentryId'] = $request->toNextDentryId;
        }
        if (!Utils::isUnset($request->toParentDentryId)) {
            $body['toParentDentryId'] = $request->toParentDentryId;
        }
        if (!Utils::isUnset($request->toPrevDentryId)) {
            $body['toPrevDentryId'] = $request->toPrevDentryId;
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
            'action' => 'CopyDentry',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/spaces/' . $spaceId . '/dentries/' . $dentryId . '/copy',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CopyDentryResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 拷贝知识库节点
     *  *
     * @param string            $spaceId
     * @param string            $dentryId
     * @param CopyDentryRequest $request  CopyDentryRequest
     *
     * @return CopyDentryResponse CopyDentryResponse
     */
    public function copyDentry($spaceId, $dentryId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CopyDentryHeaders([]);

        return $this->copyDentryWithOptions($spaceId, $dentryId, $request, $headers, $runtime);
    }

    /**
     * @summary 复制文档
     *  *
     * @param CopyDocRequest $request CopyDocRequest
     * @param CopyDocHeaders $headers CopyDocHeaders
     * @param RuntimeOptions $runtime runtime options for this request RuntimeOptions
     *
     * @return CopyDocResponse CopyDocResponse
     */
    public function copyDocWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'CopyDoc',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/dentries/copy',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CopyDocResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 复制文档
     *  *
     * @param CopyDocRequest $request CopyDocRequest
     *
     * @return CopyDocResponse CopyDocResponse
     */
    public function copyDoc($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CopyDocHeaders([]);

        return $this->copyDocWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 复制文档（应用授权）
     *  *
     * @param CopyDocWithAppAuthRequest $request CopyDocWithAppAuthRequest
     * @param CopyDocWithAppAuthHeaders $headers CopyDocWithAppAuthHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return CopyDocWithAppAuthResponse CopyDocWithAppAuthResponse
     */
    public function copyDocWithAppAuthWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->operatorId)) {
            $body['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->sourceDentryUuid)) {
            $body['sourceDentryUuid'] = $request->sourceDentryUuid;
        }
        if (!Utils::isUnset($request->targetParentDentryUuid)) {
            $body['targetParentDentryUuid'] = $request->targetParentDentryUuid;
        }
        if (!Utils::isUnset($request->targetPreDentryUuid)) {
            $body['targetPreDentryUuid'] = $request->targetPreDentryUuid;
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
            'action' => 'CopyDocWithAppAuth',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/app/dentries/copy',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CopyDocWithAppAuthResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 复制文档（应用授权）
     *  *
     * @param CopyDocWithAppAuthRequest $request CopyDocWithAppAuthRequest
     *
     * @return CopyDocWithAppAuthResponse CopyDocWithAppAuthResponse
     */
    public function copyDocWithAppAuth($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CopyDocWithAppAuthHeaders([]);

        return $this->copyDocWithAppAuthWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 拷贝知识库
     *  *
     * @param CopyWorkspaceRequest $request CopyWorkspaceRequest
     * @param CopyWorkspaceHeaders $headers CopyWorkspaceHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return CopyWorkspaceResponse CopyWorkspaceResponse
     */
    public function copyWorkspaceWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'CopyWorkspace',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/dentries/workspace/copy',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CopyWorkspaceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 拷贝知识库
     *  *
     * @param CopyWorkspaceRequest $request CopyWorkspaceRequest
     *
     * @return CopyWorkspaceResponse CopyWorkspaceResponse
     */
    public function copyWorkspace($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CopyWorkspaceHeaders([]);

        return $this->copyWorkspaceWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 异步拷贝知识库
     *  *
     * @param CopyWorkspaceAsyncRequest $request CopyWorkspaceAsyncRequest
     * @param CopyWorkspaceAsyncHeaders $headers CopyWorkspaceAsyncHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return CopyWorkspaceAsyncResponse CopyWorkspaceAsyncResponse
     */
    public function copyWorkspaceAsyncWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'CopyWorkspaceAsync',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/dentries/workspace/asyncCopy',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CopyWorkspaceAsyncResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 异步拷贝知识库
     *  *
     * @param CopyWorkspaceAsyncRequest $request CopyWorkspaceAsyncRequest
     *
     * @return CopyWorkspaceAsyncResponse CopyWorkspaceAsyncResponse
     */
    public function copyWorkspaceAsync($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CopyWorkspaceAsyncHeaders([]);

        return $this->copyWorkspaceAsyncWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建知识库节点（包括文档和文件夹）
     *  *
     * @param string              $spaceId
     * @param CreateDentryRequest $request CreateDentryRequest
     * @param CreateDentryHeaders $headers CreateDentryHeaders
     * @param RuntimeOptions      $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateDentryResponse CreateDentryResponse
     */
    public function createDentryWithOptions($spaceId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->dentryType)) {
            $body['dentryType'] = $request->dentryType;
        }
        if (!Utils::isUnset($request->documentType)) {
            $body['documentType'] = $request->documentType;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $body['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->parentDentryId)) {
            $body['parentDentryId'] = $request->parentDentryId;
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
            'action' => 'CreateDentry',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/spaces/' . $spaceId . '/dentries',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateDentryResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建知识库节点（包括文档和文件夹）
     *  *
     * @param string              $spaceId
     * @param CreateDentryRequest $request CreateDentryRequest
     *
     * @return CreateDentryResponse CreateDentryResponse
     */
    public function createDentry($spaceId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateDentryHeaders([]);

        return $this->createDentryWithOptions($spaceId, $request, $headers, $runtime);
    }

    /**
     * @summary 创建快捷方式
     *  *
     * @param CreateShortcutRequest $request CreateShortcutRequest
     * @param CreateShortcutHeaders $headers CreateShortcutHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateShortcutResponse CreateShortcutResponse
     */
    public function createShortcutWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'CreateShortcut',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/resource/shortcut/create',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateShortcutResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建快捷方式
     *  *
     * @param CreateShortcutRequest $request CreateShortcutRequest
     *
     * @return CreateShortcutResponse CreateShortcutResponse
     */
    public function createShortcut($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateShortcutHeaders([]);

        return $this->createShortcutWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建快捷方式（企业应用授权）
     *  *
     * @param CreateShortcutAPIRequest $request CreateShortcutAPIRequest
     * @param CreateShortcutAPIHeaders $headers CreateShortcutAPIHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateShortcutAPIResponse CreateShortcutAPIResponse
     */
    public function createShortcutAPIWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->operatorId)) {
            $body['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->sourceResourceId)) {
            $body['sourceResourceId'] = $request->sourceResourceId;
        }
        if (!Utils::isUnset($request->sourceResourceType)) {
            $body['sourceResourceType'] = $request->sourceResourceType;
        }
        if (!Utils::isUnset($request->targetResourceId)) {
            $body['targetResourceId'] = $request->targetResourceId;
        }
        if (!Utils::isUnset($request->targetResourceName)) {
            $body['targetResourceName'] = $request->targetResourceName;
        }
        if (!Utils::isUnset($request->targetResourceType)) {
            $body['targetResourceType'] = $request->targetResourceType;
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
            'action' => 'CreateShortcutAPI',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/app/resource/shortcut/createV3',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateShortcutAPIResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建快捷方式（企业应用授权）
     *  *
     * @param CreateShortcutAPIRequest $request CreateShortcutAPIRequest
     *
     * @return CreateShortcutAPIResponse CreateShortcutAPIResponse
     */
    public function createShortcutAPI($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateShortcutAPIHeaders([]);

        return $this->createShortcutAPIWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建快捷方式V2版(顺丰迁移使用)
     *  *
     * @param CreateShortcutForMigrateRequest $request CreateShortcutForMigrateRequest
     * @param CreateShortcutForMigrateHeaders $headers CreateShortcutForMigrateHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateShortcutForMigrateResponse CreateShortcutForMigrateResponse
     */
    public function createShortcutForMigrateWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->operatorId)) {
            $body['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->sourceResourceId)) {
            $body['sourceResourceId'] = $request->sourceResourceId;
        }
        if (!Utils::isUnset($request->sourceResourceType)) {
            $body['sourceResourceType'] = $request->sourceResourceType;
        }
        if (!Utils::isUnset($request->targetResourceId)) {
            $body['targetResourceId'] = $request->targetResourceId;
        }
        if (!Utils::isUnset($request->targetResourceName)) {
            $body['targetResourceName'] = $request->targetResourceName;
        }
        if (!Utils::isUnset($request->targetResourceType)) {
            $body['targetResourceType'] = $request->targetResourceType;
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
            'action' => 'CreateShortcutForMigrate',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/resource/shortcut/createV2',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateShortcutForMigrateResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建快捷方式V2版(顺丰迁移使用)
     *  *
     * @param CreateShortcutForMigrateRequest $request CreateShortcutForMigrateRequest
     *
     * @return CreateShortcutForMigrateResponse CreateShortcutForMigrateResponse
     */
    public function createShortcutForMigrate($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateShortcutForMigrateHeaders([]);

        return $this->createShortcutForMigrateWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建知识库
     *  *
     * @param CreateSpaceRequest $request CreateSpaceRequest
     * @param CreateSpaceHeaders $headers CreateSpaceHeaders
     * @param RuntimeOptions     $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateSpaceResponse CreateSpaceResponse
     */
    public function createSpaceWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->description)) {
            $body['description'] = $request->description;
        }
        if (!Utils::isUnset($request->icon)) {
            $body['icon'] = $request->icon;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $body['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->sectionId)) {
            $body['sectionId'] = $request->sectionId;
        }
        if (!Utils::isUnset($request->shareScope)) {
            $body['shareScope'] = $request->shareScope;
        }
        if (!Utils::isUnset($request->teamId)) {
            $body['teamId'] = $request->teamId;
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
            'action' => 'CreateSpace',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/spaces',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateSpaceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建知识库
     *  *
     * @param CreateSpaceRequest $request CreateSpaceRequest
     *
     * @return CreateSpaceResponse CreateSpaceResponse
     */
    public function createSpace($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateSpaceHeaders([]);

        return $this->createSpaceWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建小组
     *  *
     * @param CreateTeamRequest $request CreateTeamRequest
     * @param CreateTeamHeaders $headers CreateTeamHeaders
     * @param RuntimeOptions    $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateTeamResponse CreateTeamResponse
     */
    public function createTeamWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->cover)) {
            $body['cover'] = $request->cover;
        }
        if (!Utils::isUnset($request->description)) {
            $body['description'] = $request->description;
        }
        if (!Utils::isUnset($request->icon)) {
            $body['icon'] = $request->icon;
        }
        if (!Utils::isUnset($request->members)) {
            $body['members'] = $request->members;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $body['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->teamType)) {
            $body['teamType'] = $request->teamType;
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
            'action' => 'CreateTeam',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/teams',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateTeamResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建小组
     *  *
     * @param CreateTeamRequest $request CreateTeamRequest
     *
     * @return CreateTeamResponse CreateTeamResponse
     */
    public function createTeam($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateTeamHeaders([]);

        return $this->createTeamWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 跨组织迁移知识库
     *  *
     * @param CrossOrgMigrateRequest $request CrossOrgMigrateRequest
     * @param CrossOrgMigrateHeaders $headers CrossOrgMigrateHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return CrossOrgMigrateResponse CrossOrgMigrateResponse
     */
    public function crossOrgMigrateWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        $body = [];
        if (!Utils::isUnset($request->option)) {
            $body['option'] = $request->option;
        }
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'CrossOrgMigrate',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/crossOrganizations/spaces/migrate',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CrossOrgMigrateResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 跨组织迁移知识库
     *  *
     * @param CrossOrgMigrateRequest $request CrossOrgMigrateRequest
     *
     * @return CrossOrgMigrateResponse CrossOrgMigrateResponse
     */
    public function crossOrgMigrate($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CrossOrgMigrateHeaders([]);

        return $this->crossOrgMigrateWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 删除小组
     *  *
     * @param string            $teamId
     * @param DeleteTeamRequest $request DeleteTeamRequest
     * @param DeleteTeamHeaders $headers DeleteTeamHeaders
     * @param RuntimeOptions    $runtime runtime options for this request RuntimeOptions
     *
     * @return DeleteTeamResponse DeleteTeamResponse
     */
    public function deleteTeamWithOptions($teamId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'DeleteTeam',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/teams/' . $teamId . '',
            'method' => 'DELETE',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DeleteTeamResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除小组
     *  *
     * @param string            $teamId
     * @param DeleteTeamRequest $request DeleteTeamRequest
     *
     * @return DeleteTeamResponse DeleteTeamResponse
     */
    public function deleteTeam($teamId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteTeamHeaders([]);

        return $this->deleteTeamWithOptions($teamId, $request, $headers, $runtime);
    }

    /**
     * @summary 获取文档内容
     *  *
     * @param string            $dentryUuid
     * @param DocContentRequest $request    DocContentRequest
     * @param DocContentHeaders $headers    DocContentHeaders
     * @param RuntimeOptions    $runtime    runtime options for this request RuntimeOptions
     *
     * @return DocContentResponse DocContentResponse
     */
    public function docContentWithOptions($dentryUuid, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        $body = [];
        if (!Utils::isUnset($request->option)) {
            $body['option'] = $request->option;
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
            'action' => 'DocContent',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/dentries/' . $dentryUuid . '/contents',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DocContentResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取文档内容
     *  *
     * @param string            $dentryUuid
     * @param DocContentRequest $request    DocContentRequest
     *
     * @return DocContentResponse DocContentResponse
     */
    public function docContent($dentryUuid, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DocContentHeaders([]);

        return $this->docContentWithOptions($dentryUuid, $request, $headers, $runtime);
    }

    /**
     * @summary 通过委托权限方式导出文档内容
     *  *
     * @param string                                $dentryUuid
     * @param DocExportByDelegatedPermissionRequest $request    DocExportByDelegatedPermissionRequest
     * @param DocExportByDelegatedPermissionHeaders $headers    DocExportByDelegatedPermissionHeaders
     * @param RuntimeOptions                        $runtime    runtime options for this request RuntimeOptions
     *
     * @return DocExportByDelegatedPermissionResponse DocExportByDelegatedPermissionResponse
     */
    public function docExportByDelegatedPermissionWithOptions($dentryUuid, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->generateCp)) {
            $query['generateCp'] = $request->generateCp;
        }
        if (!Utils::isUnset($request->targetFormat)) {
            $query['targetFormat'] = $request->targetFormat;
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
            'action' => 'DocExportByDelegatedPermission',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/me/dentries/' . $dentryUuid . '/export',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DocExportByDelegatedPermissionResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 通过委托权限方式导出文档内容
     *  *
     * @param string                                $dentryUuid
     * @param DocExportByDelegatedPermissionRequest $request    DocExportByDelegatedPermissionRequest
     *
     * @return DocExportByDelegatedPermissionResponse DocExportByDelegatedPermissionResponse
     */
    public function docExportByDelegatedPermission($dentryUuid, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DocExportByDelegatedPermissionHeaders([]);

        return $this->docExportByDelegatedPermissionWithOptions($dentryUuid, $request, $headers, $runtime);
    }

    /**
     * @summary 以委托权限方式覆写全文
     *  *
     * @param string                                         $docKey
     * @param DocUpdateContentWithDelegatedPermissionRequest $request DocUpdateContentWithDelegatedPermissionRequest
     * @param DocUpdateContentWithDelegatedPermissionHeaders $headers DocUpdateContentWithDelegatedPermissionHeaders
     * @param RuntimeOptions                                 $runtime runtime options for this request RuntimeOptions
     *
     * @return DocUpdateContentWithDelegatedPermissionResponse DocUpdateContentWithDelegatedPermissionResponse
     */
    public function docUpdateContentWithDelegatedPermissionWithOptions($docKey, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->content)) {
            $body['content'] = $request->content;
        }
        if (!Utils::isUnset($request->dataType)) {
            $body['dataType'] = $request->dataType;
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
            'action' => 'DocUpdateContentWithDelegatedPermission',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/me/suites/documents/' . $docKey . '/overwriteContent',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DocUpdateContentWithDelegatedPermissionResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 以委托权限方式覆写全文
     *  *
     * @param string                                         $docKey
     * @param DocUpdateContentWithDelegatedPermissionRequest $request DocUpdateContentWithDelegatedPermissionRequest
     *
     * @return DocUpdateContentWithDelegatedPermissionResponse DocUpdateContentWithDelegatedPermissionResponse
     */
    public function docUpdateContentWithDelegatedPermission($docKey, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DocUpdateContentWithDelegatedPermissionHeaders([]);

        return $this->docUpdateContentWithDelegatedPermissionWithOptions($docKey, $request, $headers, $runtime);
    }

    /**
     * @summary 导出文档
     *  *
     * @param ExportDocRequest $request ExportDocRequest
     * @param ExportDocHeaders $headers ExportDocHeaders
     * @param RuntimeOptions   $runtime runtime options for this request RuntimeOptions
     *
     * @return ExportDocResponse ExportDocResponse
     */
    public function exportDocWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'ExportDoc',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/dentries/export',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ExportDocResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 导出文档
     *  *
     * @param ExportDocRequest $request ExportDocRequest
     *
     * @return ExportDocResponse ExportDocResponse
     */
    public function exportDoc($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ExportDocHeaders([]);

        return $this->exportDocWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 根据文件DentryUuid获取文件DentryId
     *  *
     * @param string                   $dentryUuid
     * @param GetDentryIdByUuidRequest $request    GetDentryIdByUuidRequest
     * @param GetDentryIdByUuidHeaders $headers    GetDentryIdByUuidHeaders
     * @param RuntimeOptions           $runtime    runtime options for this request RuntimeOptions
     *
     * @return GetDentryIdByUuidResponse GetDentryIdByUuidResponse
     */
    public function getDentryIdByUuidWithOptions($dentryUuid, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'GetDentryIdByUuid',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/dentries/' . $dentryUuid . '/queryDentryId',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetDentryIdByUuidResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据文件DentryUuid获取文件DentryId
     *  *
     * @param string                   $dentryUuid
     * @param GetDentryIdByUuidRequest $request    GetDentryIdByUuidRequest
     *
     * @return GetDentryIdByUuidResponse GetDentryIdByUuidResponse
     */
    public function getDentryIdByUuid($dentryUuid, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetDentryIdByUuidHeaders([]);

        return $this->getDentryIdByUuidWithOptions($dentryUuid, $request, $headers, $runtime);
    }

    /**
     * @summary 委托权限获取文档内容
     *  *
     * @param string               $dentryUuid
     * @param GetDocContentRequest $request    GetDocContentRequest
     * @param GetDocContentHeaders $headers    GetDocContentHeaders
     * @param RuntimeOptions       $runtime    runtime options for this request RuntimeOptions
     *
     * @return GetDocContentResponse GetDocContentResponse
     */
    public function getDocContentWithOptions($dentryUuid, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->generateCp)) {
            $query['generateCp'] = $request->generateCp;
        }
        if (!Utils::isUnset($request->targetFormat)) {
            $query['targetFormat'] = $request->targetFormat;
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
            'action' => 'GetDocContent',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/me/query/' . $dentryUuid . '/contents',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetDocContentResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 委托权限获取文档内容
     *  *
     * @param string               $dentryUuid
     * @param GetDocContentRequest $request    GetDocContentRequest
     *
     * @return GetDocContentResponse GetDocContentResponse
     */
    public function getDocContent($dentryUuid, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetDocContentHeaders([]);

        return $this->getDocContentWithOptions($dentryUuid, $request, $headers, $runtime);
    }

    /**
     * @summary 委托权限获取文档内容
     *  *
     * @param string                     $dentryUuid
     * @param GetDocContentForELMRequest $request    GetDocContentForELMRequest
     * @param GetDocContentForELMHeaders $headers    GetDocContentForELMHeaders
     * @param RuntimeOptions             $runtime    runtime options for this request RuntimeOptions
     *
     * @return GetDocContentForELMResponse GetDocContentForELMResponse
     */
    public function getDocContentForELMWithOptions($dentryUuid, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->targetFormat)) {
            $query['targetFormat'] = $request->targetFormat;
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
            'action' => 'GetDocContentForELM',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/elm/me/dentries/' . $dentryUuid . '/contents',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetDocContentForELMResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 委托权限获取文档内容
     *  *
     * @param string                     $dentryUuid
     * @param GetDocContentForELMRequest $request    GetDocContentForELMRequest
     *
     * @return GetDocContentForELMResponse GetDocContentForELMResponse
     */
    public function getDocContentForELM($dentryUuid, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetDocContentForELMHeaders([]);

        return $this->getDocContentForELMWithOptions($dentryUuid, $request, $headers, $runtime);
    }

    /**
     * @summary 获取当前企业下钉盘目录我的文件对应的空间信息
     *  *
     * @param GetMySpaceRequest $request GetMySpaceRequest
     * @param GetMySpaceHeaders $headers GetMySpaceHeaders
     * @param RuntimeOptions    $runtime runtime options for this request RuntimeOptions
     *
     * @return GetMySpaceResponse GetMySpaceResponse
     */
    public function getMySpaceWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->isMySpace)) {
            $query['isMySpace'] = $request->isMySpace;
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
            'action' => 'GetMySpace',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/me/mySpace/infos',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetMySpaceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取当前企业下钉盘目录我的文件对应的空间信息
     *  *
     * @param GetMySpaceRequest $request GetMySpaceRequest
     *
     * @return GetMySpaceResponse GetMySpaceResponse
     */
    public function getMySpace($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetMySpaceHeaders([]);

        return $this->getMySpaceWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 委托权限获取企业内公开或者或联网公开文档内容
     *  *
     * @param string                           $dentryUuid
     * @param GetOrgOrWebOpenDocContentRequest $request    GetOrgOrWebOpenDocContentRequest
     * @param GetOrgOrWebOpenDocContentHeaders $headers    GetOrgOrWebOpenDocContentHeaders
     * @param RuntimeOptions                   $runtime    runtime options for this request RuntimeOptions
     *
     * @return GetOrgOrWebOpenDocContentResponse GetOrgOrWebOpenDocContentResponse
     */
    public function getOrgOrWebOpenDocContentWithOptions($dentryUuid, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->generateCp)) {
            $query['generateCp'] = $request->generateCp;
        }
        if (!Utils::isUnset($request->scopeType)) {
            $query['scopeType'] = $request->scopeType;
        }
        if (!Utils::isUnset($request->targetFormat)) {
            $query['targetFormat'] = $request->targetFormat;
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
            'action' => 'GetOrgOrWebOpenDocContent',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/me/dentries/' . $dentryUuid . '/contents',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetOrgOrWebOpenDocContentResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 委托权限获取企业内公开或者或联网公开文档内容
     *  *
     * @param string                           $dentryUuid
     * @param GetOrgOrWebOpenDocContentRequest $request    GetOrgOrWebOpenDocContentRequest
     *
     * @return GetOrgOrWebOpenDocContentResponse GetOrgOrWebOpenDocContentResponse
     */
    public function getOrgOrWebOpenDocContent($dentryUuid, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetOrgOrWebOpenDocContentHeaders([]);

        return $this->getOrgOrWebOpenDocContentWithOptions($dentryUuid, $request, $headers, $runtime);
    }

    /**
     * @summary 查询小组主页schema （包括轮播图、公告、便捷入口）
     *  *
     * @param string           $teamId
     * @param GetSchemaRequest $request GetSchemaRequest
     * @param GetSchemaHeaders $headers GetSchemaHeaders
     * @param RuntimeOptions   $runtime runtime options for this request RuntimeOptions
     *
     * @return GetSchemaResponse GetSchemaResponse
     */
    public function getSchemaWithOptions($teamId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'GetSchema',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/teams/' . $teamId . '/schemas',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetSchemaResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询小组主页schema （包括轮播图、公告、便捷入口）
     *  *
     * @param string           $teamId
     * @param GetSchemaRequest $request GetSchemaRequest
     *
     * @return GetSchemaResponse GetSchemaResponse
     */
    public function getSchema($teamId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetSchemaHeaders([]);

        return $this->getSchemaWithOptions($teamId, $request, $headers, $runtime);
    }

    /**
     * @summary 查询目录树
     *  *
     * @param string                     $spaceId
     * @param GetSpaceDirectoriesRequest $request GetSpaceDirectoriesRequest
     * @param GetSpaceDirectoriesHeaders $headers GetSpaceDirectoriesHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return GetSpaceDirectoriesResponse GetSpaceDirectoriesResponse
     */
    public function getSpaceDirectoriesWithOptions($spaceId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->dentryId)) {
            $query['dentryId'] = $request->dentryId;
        }
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'GetSpaceDirectories',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/spaces/' . $spaceId . '/directories',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetSpaceDirectoriesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询目录树
     *  *
     * @param string                     $spaceId
     * @param GetSpaceDirectoriesRequest $request GetSpaceDirectoriesRequest
     *
     * @return GetSpaceDirectoriesResponse GetSpaceDirectoriesResponse
     */
    public function getSpaceDirectories($spaceId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetSpaceDirectoriesHeaders([]);

        return $this->getSpaceDirectoriesWithOptions($spaceId, $request, $headers, $runtime);
    }

    /**
     * @summary 获取星标信息
     *  *
     * @param string             $dentryUuid
     * @param GetStarInfoRequest $request    GetStarInfoRequest
     * @param GetStarInfoHeaders $headers    GetStarInfoHeaders
     * @param RuntimeOptions     $runtime    runtime options for this request RuntimeOptions
     *
     * @return GetStarInfoResponse GetStarInfoResponse
     */
    public function getStarInfoWithOptions($dentryUuid, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'GetStarInfo',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/dentries/' . $dentryUuid . '/starInfos',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetStarInfoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取星标信息
     *  *
     * @param string             $dentryUuid
     * @param GetStarInfoRequest $request    GetStarInfoRequest
     *
     * @return GetStarInfoResponse GetStarInfoResponse
     */
    public function getStarInfo($dentryUuid, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetStarInfoHeaders([]);

        return $this->getStarInfoWithOptions($dentryUuid, $request, $headers, $runtime);
    }

    /**
     * @summary 获取任务信息
     *  *
     * @param string             $taskId
     * @param GetTaskInfoRequest $request GetTaskInfoRequest
     * @param GetTaskInfoHeaders $headers GetTaskInfoHeaders
     * @param RuntimeOptions     $runtime runtime options for this request RuntimeOptions
     *
     * @return GetTaskInfoResponse GetTaskInfoResponse
     */
    public function getTaskInfoWithOptions($taskId, $request, $headers, $runtime)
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
            'action' => 'GetTaskInfo',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/task/info/' . $taskId . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetTaskInfoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取任务信息
     *  *
     * @param string             $taskId
     * @param GetTaskInfoRequest $request GetTaskInfoRequest
     *
     * @return GetTaskInfoResponse GetTaskInfoResponse
     */
    public function getTaskInfo($taskId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetTaskInfoHeaders([]);

        return $this->getTaskInfoWithOptions($taskId, $request, $headers, $runtime);
    }

    /**
     * @summary 查询小组详情
     *  *
     * @param string         $teamId
     * @param GetTeamRequest $request GetTeamRequest
     * @param GetTeamHeaders $headers GetTeamHeaders
     * @param RuntimeOptions $runtime runtime options for this request RuntimeOptions
     *
     * @return GetTeamResponse GetTeamResponse
     */
    public function getTeamWithOptions($teamId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'GetTeam',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/teams/' . $teamId . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetTeamResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询小组详情
     *  *
     * @param string         $teamId
     * @param GetTeamRequest $request GetTeamRequest
     *
     * @return GetTeamResponse GetTeamResponse
     */
    public function getTeam($teamId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetTeamHeaders([]);

        return $this->getTeamWithOptions($teamId, $request, $headers, $runtime);
    }

    /**
     * @summary 获取知识库下的总节点数
     *  *
     * @param GetTotalNumberOfDentriesRequest $request GetTotalNumberOfDentriesRequest
     * @param GetTotalNumberOfDentriesHeaders $headers GetTotalNumberOfDentriesHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return GetTotalNumberOfDentriesResponse GetTotalNumberOfDentriesResponse
     */
    public function getTotalNumberOfDentriesWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->includeFolder)) {
            $query['includeFolder'] = $request->includeFolder;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->spaceTypes)) {
            $query['spaceTypes'] = $request->spaceTypes;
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
            'action' => 'GetTotalNumberOfDentries',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/spaces/statistics/dentryCounts',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetTotalNumberOfDentriesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取知识库下的总节点数
     *  *
     * @param GetTotalNumberOfDentriesRequest $request GetTotalNumberOfDentriesRequest
     *
     * @return GetTotalNumberOfDentriesResponse GetTotalNumberOfDentriesResponse
     */
    public function getTotalNumberOfDentries($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetTotalNumberOfDentriesHeaders([]);

        return $this->getTotalNumberOfDentriesWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取知识库总数
     *  *
     * @param GetTotalNumberOfSpacesRequest $request GetTotalNumberOfSpacesRequest
     * @param GetTotalNumberOfSpacesHeaders $headers GetTotalNumberOfSpacesHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return GetTotalNumberOfSpacesResponse GetTotalNumberOfSpacesResponse
     */
    public function getTotalNumberOfSpacesWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'GetTotalNumberOfSpaces',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/spaces/statistics/spaceCounts',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetTotalNumberOfSpacesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取知识库总数
     *  *
     * @param GetTotalNumberOfSpacesRequest $request GetTotalNumberOfSpacesRequest
     *
     * @return GetTotalNumberOfSpacesResponse GetTotalNumberOfSpacesResponse
     */
    public function getTotalNumberOfSpaces($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetTotalNumberOfSpacesHeaders([]);

        return $this->getTotalNumberOfSpacesWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询文档免登的用户信息
     *  *
     * @param GetUserInfoByOpenTokenRequest $request GetUserInfoByOpenTokenRequest
     * @param GetUserInfoByOpenTokenHeaders $headers GetUserInfoByOpenTokenHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return GetUserInfoByOpenTokenResponse GetUserInfoByOpenTokenResponse
     */
    public function getUserInfoByOpenTokenWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->docKey)) {
            $query['docKey'] = $request->docKey;
        }
        if (!Utils::isUnset($request->openToken)) {
            $query['openToken'] = $request->openToken;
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
            'action' => 'GetUserInfoByOpenToken',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/userInfos',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetUserInfoByOpenTokenResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询文档免登的用户信息
     *  *
     * @param GetUserInfoByOpenTokenRequest $request GetUserInfoByOpenTokenRequest
     *
     * @return GetUserInfoByOpenTokenResponse GetUserInfoByOpenTokenResponse
     */
    public function getUserInfoByOpenToken($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetUserInfoByOpenTokenHeaders([]);

        return $this->getUserInfoByOpenTokenWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 根据文件DentryId获取文件DentryUuid
     *  *
     * @param string                   $dentryId
     * @param GetUuidByDentryIdRequest $request  GetUuidByDentryIdRequest
     * @param GetUuidByDentryIdHeaders $headers  GetUuidByDentryIdHeaders
     * @param RuntimeOptions           $runtime  runtime options for this request RuntimeOptions
     *
     * @return GetUuidByDentryIdResponse GetUuidByDentryIdResponse
     */
    public function getUuidByDentryIdWithOptions($dentryId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->spaceId)) {
            $query['spaceId'] = $request->spaceId;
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
            'action' => 'GetUuidByDentryId',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/dentries/' . $dentryId . '/queryDentryUuid',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetUuidByDentryIdResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据文件DentryId获取文件DentryUuid
     *  *
     * @param string                   $dentryId
     * @param GetUuidByDentryIdRequest $request  GetUuidByDentryIdRequest
     *
     * @return GetUuidByDentryIdResponse GetUuidByDentryIdResponse
     */
    public function getUuidByDentryId($dentryId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetUuidByDentryIdHeaders([]);

        return $this->getUuidByDentryIdWithOptions($dentryId, $request, $headers, $runtime);
    }

    /**
     * @summary 根据文档id或URL获取文件DentryUuid
     *  *
     * @param GetUuidByIdOrUrlRequest $request GetUuidByIdOrUrlRequest
     * @param GetUuidByIdOrUrlHeaders $headers GetUuidByIdOrUrlHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return GetUuidByIdOrUrlResponse GetUuidByIdOrUrlResponse
     */
    public function getUuidByIdOrUrlWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->idOrUrl)) {
            $query['idOrUrl'] = $request->idOrUrl;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'GetUuidByIdOrUrl',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/documents/queryDentryUuid',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetUuidByIdOrUrlResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据文档id或URL获取文件DentryUuid
     *  *
     * @param GetUuidByIdOrUrlRequest $request GetUuidByIdOrUrlRequest
     *
     * @return GetUuidByIdOrUrlResponse GetUuidByIdOrUrlResponse
     */
    public function getUuidByIdOrUrl($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetUuidByIdOrUrlHeaders([]);

        return $this->getUuidByIdOrUrlWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取知识库权限范围
     *  *
     * @param string                              $workspaceId
     * @param GetWorkspacePermissionScopesRequest $request     GetWorkspacePermissionScopesRequest
     * @param GetWorkspacePermissionScopesHeaders $headers     GetWorkspacePermissionScopesHeaders
     * @param RuntimeOptions                      $runtime     runtime options for this request RuntimeOptions
     *
     * @return GetWorkspacePermissionScopesResponse GetWorkspacePermissionScopesResponse
     */
    public function getWorkspacePermissionScopesWithOptions($workspaceId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'GetWorkspacePermissionScopes',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/workspaces/' . $workspaceId . '/members',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetWorkspacePermissionScopesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取知识库权限范围
     *  *
     * @param string                              $workspaceId
     * @param GetWorkspacePermissionScopesRequest $request     GetWorkspacePermissionScopesRequest
     *
     * @return GetWorkspacePermissionScopesResponse GetWorkspacePermissionScopesResponse
     */
    public function getWorkspacePermissionScopes($workspaceId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetWorkspacePermissionScopesHeaders([]);

        return $this->getWorkspacePermissionScopesWithOptions($workspaceId, $request, $headers, $runtime);
    }

    /**
     * @summary 以超级管理员身份转交小组
     *  *
     * @param HandoverTeamWithoutAuthRequest $request HandoverTeamWithoutAuthRequest
     * @param HandoverTeamWithoutAuthHeaders $headers HandoverTeamWithoutAuthHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return HandoverTeamWithoutAuthResponse HandoverTeamWithoutAuthResponse
     */
    public function handoverTeamWithoutAuthWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'HandoverTeamWithoutAuth',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/teams/members/handoverWithoutAuth',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return HandoverTeamWithoutAuthResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 以超级管理员身份转交小组
     *  *
     * @param HandoverTeamWithoutAuthRequest $request HandoverTeamWithoutAuthRequest
     *
     * @return HandoverTeamWithoutAuthResponse HandoverTeamWithoutAuthResponse
     */
    public function handoverTeamWithoutAuth($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new HandoverTeamWithoutAuthHeaders([]);

        return $this->handoverTeamWithoutAuthWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 知识库转交所有者
     *  *
     * @param HandoveryWorkspaceRequest $request HandoveryWorkspaceRequest
     * @param HandoveryWorkspaceHeaders $headers HandoveryWorkspaceHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return HandoveryWorkspaceResponse HandoveryWorkspaceResponse
     */
    public function handoveryWorkspaceWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'HandoveryWorkspace',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/dentries/workspace/handover',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return HandoveryWorkspaceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 知识库转交所有者
     *  *
     * @param HandoveryWorkspaceRequest $request HandoveryWorkspaceRequest
     *
     * @return HandoveryWorkspaceResponse HandoveryWorkspaceResponse
     */
    public function handoveryWorkspace($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new HandoveryWorkspaceHeaders([]);

        return $this->handoveryWorkspaceWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询小组动态
     *  *
     * @param string           $teamId
     * @param ListFeedsRequest $request ListFeedsRequest
     * @param ListFeedsHeaders $headers ListFeedsHeaders
     * @param RuntimeOptions   $runtime runtime options for this request RuntimeOptions
     *
     * @return ListFeedsResponse ListFeedsResponse
     */
    public function listFeedsWithOptions($teamId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->excludeFile)) {
            $query['excludeFile'] = $request->excludeFile;
        }
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'ListFeeds',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/teams/' . $teamId . '/feeds',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListFeedsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询小组动态
     *  *
     * @param string           $teamId
     * @param ListFeedsRequest $request ListFeedsRequest
     *
     * @return ListFeedsResponse ListFeedsResponse
     */
    public function listFeeds($teamId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListFeedsHeaders([]);

        return $this->listFeedsWithOptions($teamId, $request, $headers, $runtime);
    }

    /**
     * @summary 查询小组热门文档
     *  *
     * @param string             $teamId
     * @param ListHotDocsRequest $request ListHotDocsRequest
     * @param ListHotDocsHeaders $headers ListHotDocsHeaders
     * @param RuntimeOptions     $runtime runtime options for this request RuntimeOptions
     *
     * @return ListHotDocsResponse ListHotDocsResponse
     */
    public function listHotDocsWithOptions($teamId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'ListHotDocs',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/teams/' . $teamId . '/hotDocs',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListHotDocsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询小组热门文档
     *  *
     * @param string             $teamId
     * @param ListHotDocsRequest $request ListHotDocsRequest
     *
     * @return ListHotDocsResponse ListHotDocsResponse
     */
    public function listHotDocs($teamId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListHotDocsHeaders([]);

        return $this->listHotDocsWithOptions($teamId, $request, $headers, $runtime);
    }

    /**
     * @summary 查询企业外部成员列表
     *  *
     * @param ListOrgOuterMembersRequest $tmpReq  ListOrgOuterMembersRequest
     * @param ListOrgOuterMembersHeaders $headers ListOrgOuterMembersHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return ListOrgOuterMembersResponse ListOrgOuterMembersResponse
     */
    public function listOrgOuterMembersWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new ListOrgOuterMembersShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->dentryUuids)) {
            $request->dentryUuidsShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->dentryUuids, 'dentryUuids', 'json');
        }
        if (!Utils::isUnset($tmpReq->memberTypes)) {
            $request->memberTypesShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->memberTypes, 'memberTypes', 'json');
        }
        $body = [];
        if (!Utils::isUnset($request->dentryUuidsShrink)) {
            $body['dentryUuids'] = $request->dentryUuidsShrink;
        }
        if (!Utils::isUnset($request->maxResults)) {
            $body['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->memberTypesShrink)) {
            $body['memberTypes'] = $request->memberTypesShrink;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $body['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $body['operatorId'] = $request->operatorId;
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
            'action' => 'ListOrgOuterMembers',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/org/outerMembers',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListOrgOuterMembersResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询企业外部成员列表
     *  *
     * @param ListOrgOuterMembersRequest $request ListOrgOuterMembersRequest
     *
     * @return ListOrgOuterMembersResponse ListOrgOuterMembersResponse
     */
    public function listOrgOuterMembers($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListOrgOuterMembersHeaders([]);

        return $this->listOrgOuterMembersWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取置顶知识库列表
     *  *
     * @param ListPinSpacesRequest $request ListPinSpacesRequest
     * @param ListPinSpacesHeaders $headers ListPinSpacesHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return ListPinSpacesResponse ListPinSpacesResponse
     */
    public function listPinSpacesWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        $body = [];
        if (!Utils::isUnset($request->option)) {
            $body['option'] = $request->option;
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
            'action' => 'ListPinSpaces',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/spaces/pinLists/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListPinSpacesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取置顶知识库列表
     *  *
     * @param ListPinSpacesRequest $request ListPinSpacesRequest
     *
     * @return ListPinSpacesResponse ListPinSpacesResponse
     */
    public function listPinSpaces($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListPinSpacesHeaders([]);

        return $this->listPinSpacesWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询文档最近记录列表
     *  *
     * @param ListRecentsRequest $request ListRecentsRequest
     * @param ListRecentsHeaders $headers ListRecentsHeaders
     * @param RuntimeOptions     $runtime runtime options for this request RuntimeOptions
     *
     * @return ListRecentsResponse ListRecentsResponse
     */
    public function listRecentsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'ListRecents',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/dentries/recentRecords/lists/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListRecentsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询文档最近记录列表
     *  *
     * @param ListRecentsRequest $request ListRecentsRequest
     *
     * @return ListRecentsResponse ListRecentsResponse
     */
    public function listRecents($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListRecentsHeaders([]);

        return $this->listRecentsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询关联了知识库的团队列表
     *  *
     * @param ListRelatedSpaceTeamsRequest $request ListRelatedSpaceTeamsRequest
     * @param ListRelatedSpaceTeamsHeaders $headers ListRelatedSpaceTeamsHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return ListRelatedSpaceTeamsResponse ListRelatedSpaceTeamsResponse
     */
    public function listRelatedSpaceTeamsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->type)) {
            $query['type'] = $request->type;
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
            'action' => 'ListRelatedSpaceTeams',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/teams/relations/spaceTeams',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListRelatedSpaceTeamsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询关联了知识库的团队列表
     *  *
     * @param ListRelatedSpaceTeamsRequest $request ListRelatedSpaceTeamsRequest
     *
     * @return ListRelatedSpaceTeamsResponse ListRelatedSpaceTeamsResponse
     */
    public function listRelatedSpaceTeams($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListRelatedSpaceTeamsHeaders([]);

        return $this->listRelatedSpaceTeamsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询小组列表
     *  *
     * @param ListRelatedTeamsRequest $request ListRelatedTeamsRequest
     * @param ListRelatedTeamsHeaders $headers ListRelatedTeamsHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return ListRelatedTeamsResponse ListRelatedTeamsResponse
     */
    public function listRelatedTeamsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->type)) {
            $query['type'] = $request->type;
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
            'action' => 'ListRelatedTeams',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/teams',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListRelatedTeamsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询小组列表
     *  *
     * @param ListRelatedTeamsRequest $request ListRelatedTeamsRequest
     *
     * @return ListRelatedTeamsResponse ListRelatedTeamsResponse
     */
    public function listRelatedTeams($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListRelatedTeamsHeaders([]);

        return $this->listRelatedTeamsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询知识库分组
     *  *
     * @param string                   $teamId
     * @param ListSpaceSectionsRequest $request ListSpaceSectionsRequest
     * @param ListSpaceSectionsHeaders $headers ListSpaceSectionsHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return ListSpaceSectionsResponse ListSpaceSectionsResponse
     */
    public function listSpaceSectionsWithOptions($teamId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'ListSpaceSections',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/teams/' . $teamId . '/spaceSections',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListSpaceSectionsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询知识库分组
     *  *
     * @param string                   $teamId
     * @param ListSpaceSectionsRequest $request ListSpaceSectionsRequest
     *
     * @return ListSpaceSectionsResponse ListSpaceSectionsResponse
     */
    public function listSpaceSections($teamId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListSpaceSectionsHeaders([]);

        return $this->listSpaceSectionsWithOptions($teamId, $request, $headers, $runtime);
    }

    /**
     * @summary 获取星标列表
     *  *
     * @param ListStarsRequest $request ListStarsRequest
     * @param ListStarsHeaders $headers ListStarsHeaders
     * @param RuntimeOptions   $runtime runtime options for this request RuntimeOptions
     *
     * @return ListStarsResponse ListStarsResponse
     */
    public function listStarsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        $body = [];
        if (!Utils::isUnset($request->option)) {
            $body['option'] = $request->option;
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
            'action' => 'ListStars',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/dentries/starLists/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListStarsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取星标列表
     *  *
     * @param ListStarsRequest $request ListStarsRequest
     *
     * @return ListStarsResponse ListStarsResponse
     */
    public function listStars($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListStarsHeaders([]);

        return $this->listStarsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询小组成员列表
     *  *
     * @param string                 $teamId
     * @param ListTeamMembersRequest $request ListTeamMembersRequest
     * @param ListTeamMembersHeaders $headers ListTeamMembersHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return ListTeamMembersResponse ListTeamMembersResponse
     */
    public function listTeamMembersWithOptions($teamId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'ListTeamMembers',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/teams/' . $teamId . '/members',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListTeamMembersResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询小组成员列表
     *  *
     * @param string                 $teamId
     * @param ListTeamMembersRequest $request ListTeamMembersRequest
     *
     * @return ListTeamMembersResponse ListTeamMembersResponse
     */
    public function listTeamMembers($teamId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListTeamMembersHeaders([]);

        return $this->listTeamMembersWithOptions($teamId, $request, $headers, $runtime);
    }

    /**
     * @summary 文档定稿
     *  *
     * @param LockDocRequest $request LockDocRequest
     * @param LockDocHeaders $headers LockDocHeaders
     * @param RuntimeOptions $runtime runtime options for this request RuntimeOptions
     *
     * @return LockDocResponse LockDocResponse
     */
    public function lockDocWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'LockDoc',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/dentries/lock',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return LockDocResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 文档定稿
     *  *
     * @param LockDocRequest $request LockDocRequest
     *
     * @return LockDocResponse LockDocResponse
     */
    public function lockDoc($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new LockDocHeaders([]);

        return $this->lockDocWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 通过委托授权文档定稿
     *  *
     * @param LockDocByDelegatedPermissionRequest $request LockDocByDelegatedPermissionRequest
     * @param LockDocByDelegatedPermissionHeaders $headers LockDocByDelegatedPermissionHeaders
     * @param RuntimeOptions                      $runtime runtime options for this request RuntimeOptions
     *
     * @return LockDocByDelegatedPermissionResponse LockDocByDelegatedPermissionResponse
     */
    public function lockDocByDelegatedPermissionWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'LockDocByDelegatedPermission',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/me/dentries/lock',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return LockDocByDelegatedPermissionResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 通过委托授权文档定稿
     *  *
     * @param LockDocByDelegatedPermissionRequest $request LockDocByDelegatedPermissionRequest
     *
     * @return LockDocByDelegatedPermissionResponse LockDocByDelegatedPermissionResponse
     */
    public function lockDocByDelegatedPermission($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new LockDocByDelegatedPermissionHeaders([]);

        return $this->lockDocByDelegatedPermissionWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 标记星标
     *  *
     * @param string          $dentryUuid
     * @param MarkStarRequest $request    MarkStarRequest
     * @param MarkStarHeaders $headers    MarkStarHeaders
     * @param RuntimeOptions  $runtime    runtime options for this request RuntimeOptions
     *
     * @return MarkStarResponse MarkStarResponse
     */
    public function markStarWithOptions($dentryUuid, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'MarkStar',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/dentries/' . $dentryUuid . '/stars/mark',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return MarkStarResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 标记星标
     *  *
     * @param string          $dentryUuid
     * @param MarkStarRequest $request    MarkStarRequest
     *
     * @return MarkStarResponse MarkStarResponse
     */
    public function markStar($dentryUuid, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new MarkStarHeaders([]);

        return $this->markStarWithOptions($dentryUuid, $request, $headers, $runtime);
    }

    /**
     * @summary 移动知识库节点
     *  *
     * @param string            $spaceId
     * @param string            $dentryId
     * @param MoveDentryRequest $request  MoveDentryRequest
     * @param MoveDentryHeaders $headers  MoveDentryHeaders
     * @param RuntimeOptions    $runtime  runtime options for this request RuntimeOptions
     *
     * @return MoveDentryResponse MoveDentryResponse
     */
    public function moveDentryWithOptions($spaceId, $dentryId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->operatorId)) {
            $body['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->targetSpaceId)) {
            $body['targetSpaceId'] = $request->targetSpaceId;
        }
        if (!Utils::isUnset($request->toNextDentryId)) {
            $body['toNextDentryId'] = $request->toNextDentryId;
        }
        if (!Utils::isUnset($request->toParentDentryId)) {
            $body['toParentDentryId'] = $request->toParentDentryId;
        }
        if (!Utils::isUnset($request->toPrevDentryId)) {
            $body['toPrevDentryId'] = $request->toPrevDentryId;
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
            'action' => 'MoveDentry',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/spaces/' . $spaceId . '/dentries/' . $dentryId . '/move',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return MoveDentryResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 移动知识库节点
     *  *
     * @param string            $spaceId
     * @param string            $dentryId
     * @param MoveDentryRequest $request  MoveDentryRequest
     *
     * @return MoveDentryResponse MoveDentryResponse
     */
    public function moveDentry($spaceId, $dentryId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new MoveDentryHeaders([]);

        return $this->moveDentryWithOptions($spaceId, $dentryId, $request, $headers, $runtime);
    }

    /**
     * @summary 置顶知识库
     *  *
     * @param string          $spaceId
     * @param PinSpaceRequest $request PinSpaceRequest
     * @param PinSpaceHeaders $headers PinSpaceHeaders
     * @param RuntimeOptions  $runtime runtime options for this request RuntimeOptions
     *
     * @return PinSpaceResponse PinSpaceResponse
     */
    public function pinSpaceWithOptions($spaceId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'PinSpace',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/spaces/' . $spaceId . '/pin',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return PinSpaceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 置顶知识库
     *  *
     * @param string          $spaceId
     * @param PinSpaceRequest $request PinSpaceRequest
     *
     * @return PinSpaceResponse PinSpaceResponse
     */
    public function pinSpace($spaceId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new PinSpaceHeaders([]);

        return $this->pinSpaceWithOptions($spaceId, $request, $headers, $runtime);
    }

    /**
     * @summary 查询知识库节点（包括文档和文件夹）
     *  *
     * @param string             $spaceId
     * @param string             $dentryId
     * @param QueryDentryRequest $request  QueryDentryRequest
     * @param QueryDentryHeaders $headers  QueryDentryHeaders
     * @param RuntimeOptions     $runtime  runtime options for this request RuntimeOptions
     *
     * @return QueryDentryResponse QueryDentryResponse
     */
    public function queryDentryWithOptions($spaceId, $dentryId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->includeSpace)) {
            $query['includeSpace'] = $request->includeSpace;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'QueryDentry',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/spaces/' . $spaceId . '/dentries/' . $dentryId . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryDentryResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询知识库节点（包括文档和文件夹）
     *  *
     * @param string             $spaceId
     * @param string             $dentryId
     * @param QueryDentryRequest $request  QueryDentryRequest
     *
     * @return QueryDentryResponse QueryDentryResponse
     */
    public function queryDentry($spaceId, $dentryId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryDentryHeaders([]);

        return $this->queryDentryWithOptions($spaceId, $dentryId, $request, $headers, $runtime);
    }

    /**
     * @summary 获取文档内容
     *  *
     * @param string                 $dentryUuid
     * @param QueryDocContentRequest $request    QueryDocContentRequest
     * @param QueryDocContentHeaders $headers    QueryDocContentHeaders
     * @param RuntimeOptions         $runtime    runtime options for this request RuntimeOptions
     *
     * @return QueryDocContentResponse QueryDocContentResponse
     */
    public function queryDocContentWithOptions($dentryUuid, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->targetFormat)) {
            $query['targetFormat'] = $request->targetFormat;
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
            'action' => 'QueryDocContent',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/query/' . $dentryUuid . '/contents',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryDocContentResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取文档内容
     *  *
     * @param string                 $dentryUuid
     * @param QueryDocContentRequest $request    QueryDocContentRequest
     *
     * @return QueryDocContentResponse QueryDocContentResponse
     */
    public function queryDocContent($dentryUuid, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryDocContentHeaders([]);

        return $this->queryDocContentWithOptions($dentryUuid, $request, $headers, $runtime);
    }

    /**
     * @summary 通过taskId查询文档导出任务状态
     *  *
     * @param QueryExportTaskRequest $request QueryExportTaskRequest
     * @param QueryExportTaskHeaders $headers QueryExportTaskHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryExportTaskResponse QueryExportTaskResponse
     */
    public function queryExportTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->taskId)) {
            $query['taskId'] = $request->taskId;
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
            'action' => 'QueryExportTask',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/me/export/task/query',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryExportTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 通过taskId查询文档导出任务状态
     *  *
     * @param QueryExportTaskRequest $request QueryExportTaskRequest
     *
     * @return QueryExportTaskResponse QueryExportTaskResponse
     */
    public function queryExportTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryExportTaskHeaders([]);

        return $this->queryExportTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询文档内容获取任务状态
     *  *
     * @param string                    $dentryUuid
     * @param QueryGetContentJobRequest $request    QueryGetContentJobRequest
     * @param QueryGetContentJobHeaders $headers    QueryGetContentJobHeaders
     * @param RuntimeOptions            $runtime    runtime options for this request RuntimeOptions
     *
     * @return QueryGetContentJobResponse QueryGetContentJobResponse
     */
    public function queryGetContentJobWithOptions($dentryUuid, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->taskId)) {
            $query['taskId'] = $request->taskId;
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
            'action' => 'QueryGetContentJob',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/contents/' . $dentryUuid . '/jobStatuses',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryGetContentJobResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询文档内容获取任务状态
     *  *
     * @param string                    $dentryUuid
     * @param QueryGetContentJobRequest $request    QueryGetContentJobRequest
     *
     * @return QueryGetContentJobResponse QueryGetContentJobResponse
     */
    public function queryGetContentJob($dentryUuid, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryGetContentJobHeaders([]);

        return $this->queryGetContentJobWithOptions($dentryUuid, $request, $headers, $runtime);
    }

    /**
     * @summary 根据链接查询节点或知识库信息
     *  *
     * @param QueryItemByUrlRequest $request QueryItemByUrlRequest
     * @param QueryItemByUrlHeaders $headers QueryItemByUrlHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryItemByUrlResponse QueryItemByUrlResponse
     */
    public function queryItemByUrlWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->url)) {
            $query['url'] = $request->url;
        }
        if (!Utils::isUnset($request->withStatisticalInfo)) {
            $query['withStatisticalInfo'] = $request->withStatisticalInfo;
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
            'action' => 'QueryItemByUrl',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/items',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryItemByUrlResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据链接查询节点或知识库信息
     *  *
     * @param QueryItemByUrlRequest $request QueryItemByUrlRequest
     *
     * @return QueryItemByUrlResponse QueryItemByUrlResponse
     */
    public function queryItemByUrl($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryItemByUrlHeaders([]);

        return $this->queryItemByUrlWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询用户的「我的文档」
     *  *
     * @param string                $unionId
     * @param QueryMineSpaceRequest $request QueryMineSpaceRequest
     * @param QueryMineSpaceHeaders $headers QueryMineSpaceHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryMineSpaceResponse QueryMineSpaceResponse
     */
    public function queryMineSpaceWithOptions($unionId, $request, $headers, $runtime)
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
            'action' => 'QueryMineSpace',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/spaces/users/' . $unionId . '/mine',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryMineSpaceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询用户的「我的文档」
     *  *
     * @param string                $unionId
     * @param QueryMineSpaceRequest $request QueryMineSpaceRequest
     *
     * @return QueryMineSpaceResponse QueryMineSpaceResponse
     */
    public function queryMineSpace($unionId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryMineSpaceHeaders([]);

        return $this->queryMineSpaceWithOptions($unionId, $request, $headers, $runtime);
    }

    /**
     * @summary 查询最近列表
     *  *
     * @param QueryRecentListRequest $request QueryRecentListRequest
     * @param QueryRecentListHeaders $headers QueryRecentListHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryRecentListResponse QueryRecentListResponse
     */
    public function queryRecentListWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->creatorType)) {
            $query['creatorType'] = $request->creatorType;
        }
        if (!Utils::isUnset($request->fileType)) {
            $query['fileType'] = $request->fileType;
        }
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->recentType)) {
            $query['recentType'] = $request->recentType;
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
            'action' => 'QueryRecentList',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/spaces/docs/recent',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryRecentListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询最近列表
     *  *
     * @param QueryRecentListRequest $request QueryRecentListRequest
     *
     * @return QueryRecentListResponse QueryRecentListResponse
     */
    public function queryRecentList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryRecentListHeaders([]);

        return $this->queryRecentListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询指定知识库信息
     *  *
     * @param string            $spaceId
     * @param QuerySpaceRequest $request QuerySpaceRequest
     * @param QuerySpaceHeaders $headers QuerySpaceHeaders
     * @param RuntimeOptions    $runtime runtime options for this request RuntimeOptions
     *
     * @return QuerySpaceResponse QuerySpaceResponse
     */
    public function querySpaceWithOptions($spaceId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'QuerySpace',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/spaces/' . $spaceId . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QuerySpaceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询指定知识库信息
     *  *
     * @param string            $spaceId
     * @param QuerySpaceRequest $request QuerySpaceRequest
     *
     * @return QuerySpaceResponse QuerySpaceResponse
     */
    public function querySpace($spaceId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QuerySpaceHeaders([]);

        return $this->querySpaceWithOptions($spaceId, $request, $headers, $runtime);
    }

    /**
     * @summary 查询与我关联的知识库列表（支持筛选小组）
     *  *
     * @param RelatedSpacesRequest $request RelatedSpacesRequest
     * @param RelatedSpacesHeaders $headers RelatedSpacesHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return RelatedSpacesResponse RelatedSpacesResponse
     */
    public function relatedSpacesWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->teamId)) {
            $query['teamId'] = $request->teamId;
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
            'action' => 'RelatedSpaces',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/relations/spaces',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return RelatedSpacesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询与我关联的知识库列表（支持筛选小组）
     *  *
     * @param RelatedSpacesRequest $request RelatedSpacesRequest
     *
     * @return RelatedSpacesResponse RelatedSpacesResponse
     */
    public function relatedSpaces($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new RelatedSpacesHeaders([]);

        return $this->relatedSpacesWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 移除小组成员
     *  *
     * @param string                   $teamId
     * @param RemoveTeamMembersRequest $request RemoveTeamMembersRequest
     * @param RemoveTeamMembersHeaders $headers RemoveTeamMembersHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return RemoveTeamMembersResponse RemoveTeamMembersResponse
     */
    public function removeTeamMembersWithOptions($teamId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->members)) {
            $body['members'] = $request->members;
        }
        if (!Utils::isUnset($request->notify)) {
            $body['notify'] = $request->notify;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $body['operatorId'] = $request->operatorId;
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
            'action' => 'RemoveTeamMembers',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/teams/' . $teamId . '/members/remove',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return RemoveTeamMembersResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 移除小组成员
     *  *
     * @param string                   $teamId
     * @param RemoveTeamMembersRequest $request RemoveTeamMembersRequest
     *
     * @return RemoveTeamMembersResponse RemoveTeamMembersResponse
     */
    public function removeTeamMembers($teamId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new RemoveTeamMembersHeaders([]);

        return $this->removeTeamMembersWithOptions($teamId, $request, $headers, $runtime);
    }

    /**
     * @summary 知识库节点（包括文档和文件夹）重命名
     *  *
     * @param string              $spaceId
     * @param string              $dentryId
     * @param RenameDentryRequest $request  RenameDentryRequest
     * @param RenameDentryHeaders $headers  RenameDentryHeaders
     * @param RuntimeOptions      $runtime  runtime options for this request RuntimeOptions
     *
     * @return RenameDentryResponse RenameDentryResponse
     */
    public function renameDentryWithOptions($spaceId, $dentryId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->name)) {
            $query['name'] = $request->name;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'RenameDentry',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/spaces/' . $spaceId . '/dentries/' . $dentryId . '/rename',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return RenameDentryResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 知识库节点（包括文档和文件夹）重命名
     *  *
     * @param string              $spaceId
     * @param string              $dentryId
     * @param RenameDentryRequest $request  RenameDentryRequest
     *
     * @return RenameDentryResponse RenameDentryResponse
     */
    public function renameDentry($spaceId, $dentryId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new RenameDentryHeaders([]);

        return $this->renameDentryWithOptions($spaceId, $dentryId, $request, $headers, $runtime);
    }

    /**
     * @summary 添加或修改小组成员
     *  *
     * @param string                 $teamId
     * @param SaveTeamMembersRequest $request SaveTeamMembersRequest
     * @param SaveTeamMembersHeaders $headers SaveTeamMembersHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return SaveTeamMembersResponse SaveTeamMembersResponse
     */
    public function saveTeamMembersWithOptions($teamId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->members)) {
            $body['members'] = $request->members;
        }
        if (!Utils::isUnset($request->notify)) {
            $body['notify'] = $request->notify;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $body['operatorId'] = $request->operatorId;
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
            'action' => 'SaveTeamMembers',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/teams/' . $teamId . '/members',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SaveTeamMembersResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 添加或修改小组成员
     *  *
     * @param string                 $teamId
     * @param SaveTeamMembersRequest $request SaveTeamMembersRequest
     *
     * @return SaveTeamMembersResponse SaveTeamMembersResponse
     */
    public function saveTeamMembers($teamId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SaveTeamMembersHeaders([]);

        return $this->saveTeamMembersWithOptions($teamId, $request, $headers, $runtime);
    }

    /**
     * @summary 搜索知识库和节点
     *  *
     * @param SearchRequest  $request SearchRequest
     * @param SearchHeaders  $headers SearchHeaders
     * @param RuntimeOptions $runtime runtime options for this request RuntimeOptions
     *
     * @return SearchResponse SearchResponse
     */
    public function searchWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->dentryRequest)) {
            $body['dentryRequest'] = $request->dentryRequest;
        }
        if (!Utils::isUnset($request->keyword)) {
            $body['keyword'] = $request->keyword;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $body['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->spaceRequest)) {
            $body['spaceRequest'] = $request->spaceRequest;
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
            'action' => 'Search',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/search',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SearchResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 搜索知识库和节点
     *  *
     * @param SearchRequest $request SearchRequest
     *
     * @return SearchResponse SearchResponse
     */
    public function search($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SearchHeaders([]);

        return $this->searchWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 搜索模板中心模板
     *  *
     * @param SearchTemplatesRequest $request SearchTemplatesRequest
     * @param SearchTemplatesHeaders $headers SearchTemplatesHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return SearchTemplatesResponse SearchTemplatesResponse
     */
    public function searchTemplatesWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        $body = [];
        if (!Utils::isUnset($request->option)) {
            $body['option'] = $request->option;
        }
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'SearchTemplates',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/templates/search',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SearchTemplatesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 搜索模板中心模板
     *  *
     * @param SearchTemplatesRequest $request SearchTemplatesRequest
     *
     * @return SearchTemplatesResponse SearchTemplatesResponse
     */
    public function searchTemplates($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SearchTemplatesHeaders([]);

        return $this->searchTemplatesWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取文件打开链接
     *  *
     * @param ShareUrlRequest $request ShareUrlRequest
     * @param ShareUrlHeaders $headers ShareUrlHeaders
     * @param RuntimeOptions  $runtime runtime options for this request RuntimeOptions
     *
     * @return ShareUrlResponse ShareUrlResponse
     */
    public function shareUrlWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'ShareUrl',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/dentries/shareUrls/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ShareUrlResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取文件打开链接
     *  *
     * @param ShareUrlRequest $request ShareUrlRequest
     *
     * @return ShareUrlResponse ShareUrlResponse
     */
    public function shareUrl($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ShareUrlHeaders([]);

        return $this->shareUrlWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 通过dentryUuid提交文档导出任务
     *  *
     * @param SubmitExportJobRequest $request SubmitExportJobRequest
     * @param SubmitExportJobHeaders $headers SubmitExportJobHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return SubmitExportJobResponse SubmitExportJobResponse
     */
    public function submitExportJobWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->dentryUuid)) {
            $body['dentryUuid'] = $request->dentryUuid;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $body['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->targetFormat)) {
            $body['targetFormat'] = $request->targetFormat;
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
            'action' => 'SubmitExportJob',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/me/export/submit',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SubmitExportJobResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 通过dentryUuid提交文档导出任务
     *  *
     * @param SubmitExportJobRequest $request SubmitExportJobRequest
     *
     * @return SubmitExportJobResponse SubmitExportJobResponse
     */
    public function submitExportJob($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SubmitExportJobHeaders([]);

        return $this->submitExportJobWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 提交文档内容获取任务
     *  *
     * @param string                     $dentryUuid
     * @param SubmitGetContentJobRequest $request    SubmitGetContentJobRequest
     * @param SubmitGetContentJobHeaders $headers    SubmitGetContentJobHeaders
     * @param RuntimeOptions             $runtime    runtime options for this request RuntimeOptions
     *
     * @return SubmitGetContentJobResponse SubmitGetContentJobResponse
     */
    public function submitGetContentJobWithOptions($dentryUuid, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->targetFormat)) {
            $query['targetFormat'] = $request->targetFormat;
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
            'action' => 'SubmitGetContentJob',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/contents/' . $dentryUuid . '/jobs',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SubmitGetContentJobResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 提交文档内容获取任务
     *  *
     * @param string                     $dentryUuid
     * @param SubmitGetContentJobRequest $request    SubmitGetContentJobRequest
     *
     * @return SubmitGetContentJobResponse SubmitGetContentJobResponse
     */
    public function submitGetContentJob($dentryUuid, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SubmitGetContentJobHeaders([]);

        return $this->submitGetContentJobWithOptions($dentryUuid, $request, $headers, $runtime);
    }

    /**
     * @summary 获取知识库模板列表
     *  *
     * @param TeamTemplatesRequest $request TeamTemplatesRequest
     * @param TeamTemplatesHeaders $headers TeamTemplatesHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return TeamTemplatesResponse TeamTemplatesResponse
     */
    public function teamTemplatesWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        $body = [];
        if (!Utils::isUnset($request->option)) {
            $body['option'] = $request->option;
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
            'action' => 'TeamTemplates',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/workspaces/templates/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return TeamTemplatesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取知识库模板列表
     *  *
     * @param TeamTemplatesRequest $request TeamTemplatesRequest
     *
     * @return TeamTemplatesResponse TeamTemplatesResponse
     */
    public function teamTemplates($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new TeamTemplatesHeaders([]);

        return $this->teamTemplatesWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取模板分类列表
     *  *
     * @param TemplateCategoriesRequest $request TemplateCategoriesRequest
     * @param TemplateCategoriesHeaders $headers TemplateCategoriesHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return TemplateCategoriesResponse TemplateCategoriesResponse
     */
    public function templateCategoriesWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        $body = [];
        if (!Utils::isUnset($request->option)) {
            $body['option'] = $request->option;
        }
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'TemplateCategories',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/templates/categories/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return TemplateCategoriesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取模板分类列表
     *  *
     * @param TemplateCategoriesRequest $request TemplateCategoriesRequest
     *
     * @return TemplateCategoriesResponse TemplateCategoriesResponse
     */
    public function templateCategories($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new TemplateCategoriesHeaders([]);

        return $this->templateCategoriesWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 取消文档定稿
     *  *
     * @param UnlockDocRequest $request UnlockDocRequest
     * @param UnlockDocHeaders $headers UnlockDocHeaders
     * @param RuntimeOptions   $runtime runtime options for this request RuntimeOptions
     *
     * @return UnlockDocResponse UnlockDocResponse
     */
    public function unlockDocWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'UnlockDoc',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/dentries/unlock',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UnlockDocResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 取消文档定稿
     *  *
     * @param UnlockDocRequest $request UnlockDocRequest
     *
     * @return UnlockDocResponse UnlockDocResponse
     */
    public function unlockDoc($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UnlockDocHeaders([]);

        return $this->unlockDocWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 通过委托授权取消文档定稿
     *  *
     * @param UnlockDocByDelegatedPermissionRequest $request UnlockDocByDelegatedPermissionRequest
     * @param UnlockDocByDelegatedPermissionHeaders $headers UnlockDocByDelegatedPermissionHeaders
     * @param RuntimeOptions                        $runtime runtime options for this request RuntimeOptions
     *
     * @return UnlockDocByDelegatedPermissionResponse UnlockDocByDelegatedPermissionResponse
     */
    public function unlockDocByDelegatedPermissionWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->param)) {
            $body['param'] = $request->param;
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
            'action' => 'UnlockDocByDelegatedPermission',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/me/dentries/unlock',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UnlockDocByDelegatedPermissionResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 通过委托授权取消文档定稿
     *  *
     * @param UnlockDocByDelegatedPermissionRequest $request UnlockDocByDelegatedPermissionRequest
     *
     * @return UnlockDocByDelegatedPermissionResponse UnlockDocByDelegatedPermissionResponse
     */
    public function unlockDocByDelegatedPermission($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UnlockDocByDelegatedPermissionHeaders([]);

        return $this->unlockDocByDelegatedPermissionWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 取消标记星标
     *  *
     * @param string            $dentryUuid
     * @param UnmarkStarRequest $request    UnmarkStarRequest
     * @param UnmarkStarHeaders $headers    UnmarkStarHeaders
     * @param RuntimeOptions    $runtime    runtime options for this request RuntimeOptions
     *
     * @return UnmarkStarResponse UnmarkStarResponse
     */
    public function unmarkStarWithOptions($dentryUuid, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'UnmarkStar',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/dentries/' . $dentryUuid . '/stars/unmark',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UnmarkStarResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 取消标记星标
     *  *
     * @param string            $dentryUuid
     * @param UnmarkStarRequest $request    UnmarkStarRequest
     *
     * @return UnmarkStarResponse UnmarkStarResponse
     */
    public function unmarkStar($dentryUuid, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UnmarkStarHeaders([]);

        return $this->unmarkStarWithOptions($dentryUuid, $request, $headers, $runtime);
    }

    /**
     * @summary 取消置顶知识库
     *  *
     * @param string            $spaceId
     * @param UnpinSpaceRequest $request UnpinSpaceRequest
     * @param UnpinSpaceHeaders $headers UnpinSpaceHeaders
     * @param RuntimeOptions    $runtime runtime options for this request RuntimeOptions
     *
     * @return UnpinSpaceResponse UnpinSpaceResponse
     */
    public function unpinSpaceWithOptions($spaceId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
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
            'action' => 'UnpinSpace',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/spaces/' . $spaceId . '/unpin',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UnpinSpaceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 取消置顶知识库
     *  *
     * @param string            $spaceId
     * @param UnpinSpaceRequest $request UnpinSpaceRequest
     *
     * @return UnpinSpaceResponse UnpinSpaceResponse
     */
    public function unpinSpace($spaceId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UnpinSpaceHeaders([]);

        return $this->unpinSpaceWithOptions($spaceId, $request, $headers, $runtime);
    }

    /**
     * @summary 更新小组
     *  *
     * @param string            $teamId
     * @param UpdateTeamRequest $request UpdateTeamRequest
     * @param UpdateTeamHeaders $headers UpdateTeamHeaders
     * @param RuntimeOptions    $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateTeamResponse UpdateTeamResponse
     */
    public function updateTeamWithOptions($teamId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->description)) {
            $body['description'] = $request->description;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $body['operatorId'] = $request->operatorId;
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
            'action' => 'UpdateTeam',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/teams/' . $teamId . '',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateTeamResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新小组
     *  *
     * @param string            $teamId
     * @param UpdateTeamRequest $request UpdateTeamRequest
     *
     * @return UpdateTeamResponse UpdateTeamResponse
     */
    public function updateTeam($teamId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateTeamHeaders([]);

        return $this->updateTeamWithOptions($teamId, $request, $headers, $runtime);
    }

    /**
     * @summary 用户模板列表
     *  *
     * @param UserTemplatesRequest $request UserTemplatesRequest
     * @param UserTemplatesHeaders $headers UserTemplatesHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return UserTemplatesResponse UserTemplatesResponse
     */
    public function userTemplatesWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorId)) {
            $query['operatorId'] = $request->operatorId;
        }
        $body = [];
        if (!Utils::isUnset($request->option)) {
            $body['option'] = $request->option;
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
            'action' => 'UserTemplates',
            'version' => 'doc_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/doc/users/templates/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UserTemplatesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 用户模板列表
     *  *
     * @param UserTemplatesRequest $request UserTemplatesRequest
     *
     * @return UserTemplatesResponse UserTemplatesResponse
     */
    public function userTemplates($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UserTemplatesHeaders([]);

        return $this->userTemplatesWithOptions($request, $headers, $runtime);
    }
}
