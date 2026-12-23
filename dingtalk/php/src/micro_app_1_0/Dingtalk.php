<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0;

use AlibabaCloud\OpenApiUtil\OpenApiUtilClient;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AddAppRolesToMemberHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AddAppRolesToMemberRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AddAppRolesToMemberResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AddAppToWorkBenchGroupHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AddAppToWorkBenchGroupRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AddAppToWorkBenchGroupResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AddMemberToAppRoleHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AddMemberToAppRoleRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AddMemberToAppRoleResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AnheiPRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AnheiPResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AnheiTest888Request;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AnheiTest888Response;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AnheiTestBRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AnheiTestBResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AnheiTestNineRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AnheiTestNineResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AppStatusManagerTestRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AppStatusManagerTestResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AyunTestOnlineRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AyunTestOnlineResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AyunTestRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\AyunTestResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\CreateAgentHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\CreateAgentRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\CreateAgentResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\CreateApaasAppHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\CreateApaasAppRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\CreateApaasAppResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\CreateInnerAppHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\CreateInnerAppRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\CreateInnerAppResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\DeleteAppHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\DeleteAppRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\DeleteAppResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\DeleteAppRoleHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\DeleteAppRoleRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\DeleteAppRoleResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\DeleteInnerAppHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\DeleteInnerAppRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\DeleteInnerAppResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\EnableRobotHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\EnableRobotRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\EnableRobotResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetApaasAppHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetApaasAppRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetApaasAppResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetAppResourceUseInfoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetAppResourceUseInfoRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetAppResourceUseInfoResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetAppRoleScopeByRoleIdHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetAppRoleScopeByRoleIdRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetAppRoleScopeByRoleIdResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetInnerAppHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetInnerAppInfoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetInnerAppInfoRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetInnerAppInfoResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetInnerAppRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetInnerAppResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetMicroAppScopeHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetMicroAppScopeRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetMicroAppScopeResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetMicroAppUserAccessHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetMicroAppUserAccessRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetMicroAppUserAccessResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetPublishAuditHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetPublishAuditRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetPublishAuditResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetUserAppDevAccessHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetUserAppDevAccessRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetUserAppDevAccessResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetVersionInfoRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\GetVersionInfoResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\InactiveAppHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\InactiveAppRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\InactiveAppResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\IsOrgMicroAppVisibleByUserIdHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\IsOrgMicroAppVisibleByUserIdRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\IsOrgMicroAppVisibleByUserIdResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListAllAppHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListAllAppRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListAllAppResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListAllInnerAppsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListAllInnerAppsRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListAllInnerAppsResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListAppByClientIdHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListAppByClientIdRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListAppByClientIdResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListAppPermissionsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListAppPermissionsRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListAppPermissionsResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListAppRoleScopesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListAppRoleScopesRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListAppRoleScopesResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListInnerAppHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListInnerAppRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListInnerAppResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListInnerAppVersionHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListInnerAppVersionRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListInnerAppVersionResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListInnerWebAppsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListInnerWebAppsRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListInnerWebAppsResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListPendingPublishAuditsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListPendingPublishAuditsRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListPendingPublishAuditsResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListRoleInfoByUserHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListRoleInfoByUserRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListRoleInfoByUserResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListUserVilebleAppHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListUserVilebleAppRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListUserVilebleAppResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\OfflineRobotHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\OfflineRobotRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\OfflineRobotResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\PageInnerAppHistoryVersionHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\PageInnerAppHistoryVersionRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\PageInnerAppHistoryVersionResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\PublishInnerAppVersionHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\PublishInnerAppVersionRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\PublishInnerAppVersionResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\QueryCreateEnterpriseAgentHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\QueryCreateEnterpriseAgentRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\QueryCreateEnterpriseAgentResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\RebuildRoleScopeForAppRoleHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\RebuildRoleScopeForAppRoleRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\RebuildRoleScopeForAppRoleResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\RegisterCustomAppRoleHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\RegisterCustomAppRoleRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\RegisterCustomAppRoleResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\RemoveApaasAppHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\RemoveApaasAppRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\RemoveApaasAppResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\RemoveMemberForAppRoleHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\RemoveMemberForAppRoleRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\RemoveMemberForAppRoleResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\RollbackInnerAppVersionHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\RollbackInnerAppVersionRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\RollbackInnerAppVersionResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\SetMicroAppScopeHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\SetMicroAppScopeRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\SetMicroAppScopeResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\SubmitCreateEnterpriseAgentHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\SubmitCreateEnterpriseAgentRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\SubmitCreateEnterpriseAgentResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\UpdateApaasAppHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\UpdateApaasAppRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\UpdateApaasAppResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\UpdateAppRoleInfoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\UpdateAppRoleInfoRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\UpdateAppRoleInfoResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\UpdateInnerAppHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\UpdateInnerAppRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\UpdateInnerAppResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\UpdatePublishAuditResultHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\UpdatePublishAuditResultRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\UpdatePublishAuditResultResponse;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\UpdateRobotHeaders;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\UpdateRobotRequest;
use AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\UpdateRobotResponse;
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
     * @summary 给指定成员添加角色
     *  *
     * @param string                     $agentId
     * @param AddAppRolesToMemberRequest $request AddAppRolesToMemberRequest
     * @param AddAppRolesToMemberHeaders $headers AddAppRolesToMemberHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return AddAppRolesToMemberResponse AddAppRolesToMemberResponse
     */
    public function addAppRolesToMemberWithOptions($agentId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->memberId)) {
            $body['memberId'] = $request->memberId;
        }
        if (!Utils::isUnset($request->memberType)) {
            $body['memberType'] = $request->memberType;
        }
        if (!Utils::isUnset($request->opUserId)) {
            $body['opUserId'] = $request->opUserId;
        }
        if (!Utils::isUnset($request->roleList)) {
            $body['roleList'] = $request->roleList;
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
            'action' => 'AddAppRolesToMember',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps/' . $agentId . '/members/roles',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return AddAppRolesToMemberResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 给指定成员添加角色
     *  *
     * @param string                     $agentId
     * @param AddAppRolesToMemberRequest $request AddAppRolesToMemberRequest
     *
     * @return AddAppRolesToMemberResponse AddAppRolesToMemberResponse
     */
    public function addAppRolesToMember($agentId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AddAppRolesToMemberHeaders([]);

        return $this->addAppRolesToMemberWithOptions($agentId, $request, $headers, $runtime);
    }

    /**
     * @summary 添加应用到工作台分组
     *  *
     * @param string                        $agentId
     * @param AddAppToWorkBenchGroupRequest $request AddAppToWorkBenchGroupRequest
     * @param AddAppToWorkBenchGroupHeaders $headers AddAppToWorkBenchGroupHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return AddAppToWorkBenchGroupResponse AddAppToWorkBenchGroupResponse
     */
    public function addAppToWorkBenchGroupWithOptions($agentId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->componentId)) {
            $body['componentId'] = $request->componentId;
        }
        if (!Utils::isUnset($request->ecologicalCorpId)) {
            $body['ecologicalCorpId'] = $request->ecologicalCorpId;
        }
        if (!Utils::isUnset($request->opUnionId)) {
            $body['opUnionId'] = $request->opUnionId;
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
            'action' => 'AddAppToWorkBenchGroup',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps/' . $agentId . '/addToWorkBenchGroup',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AddAppToWorkBenchGroupResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 添加应用到工作台分组
     *  *
     * @param string                        $agentId
     * @param AddAppToWorkBenchGroupRequest $request AddAppToWorkBenchGroupRequest
     *
     * @return AddAppToWorkBenchGroupResponse AddAppToWorkBenchGroupResponse
     */
    public function addAppToWorkBenchGroup($agentId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AddAppToWorkBenchGroupHeaders([]);

        return $this->addAppToWorkBenchGroupWithOptions($agentId, $request, $headers, $runtime);
    }

    /**
     * @summary 给指定角色添加人员
     *  *
     * @param string                    $agentId
     * @param string                    $roleId
     * @param AddMemberToAppRoleRequest $request AddMemberToAppRoleRequest
     * @param AddMemberToAppRoleHeaders $headers AddMemberToAppRoleHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return AddMemberToAppRoleResponse AddMemberToAppRoleResponse
     */
    public function addMemberToAppRoleWithOptions($agentId, $roleId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->deptIdList)) {
            $body['deptIdList'] = $request->deptIdList;
        }
        if (!Utils::isUnset($request->opUserId)) {
            $body['opUserId'] = $request->opUserId;
        }
        if (!Utils::isUnset($request->scopeVersion)) {
            $body['scopeVersion'] = $request->scopeVersion;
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
            'action' => 'AddMemberToAppRole',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps/' . $agentId . '/roles/' . $roleId . '/members',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return AddMemberToAppRoleResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 给指定角色添加人员
     *  *
     * @param string                    $agentId
     * @param string                    $roleId
     * @param AddMemberToAppRoleRequest $request AddMemberToAppRoleRequest
     *
     * @return AddMemberToAppRoleResponse AddMemberToAppRoleResponse
     */
    public function addMemberToAppRole($agentId, $roleId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AddMemberToAppRoleHeaders([]);

        return $this->addMemberToAppRoleWithOptions($agentId, $roleId, $request, $headers, $runtime);
    }

    /**
     * @summary AnheiP
     *  *
     * @param AnheiPRequest  $request AnheiPRequest
     * @param string[]       $headers map
     * @param RuntimeOptions $runtime runtime options for this request RuntimeOptions
     *
     * @return AnheiPResponse AnheiPResponse
     */
    public function anheiPWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $req = new OpenApiRequest([
            'headers' => $headers,
        ]);
        $params = new Params([
            'action' => 'AnheiP',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/anheiP',
            'method' => 'GET',
            'authType' => 'Anonymous',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AnheiPResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary AnheiP
     *  *
     * @param AnheiPRequest $request AnheiPRequest
     *
     * @return AnheiPResponse AnheiPResponse
     */
    public function anheiP($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = [];

        return $this->anheiPWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary AnheiTest888
     *  *
     * @param AnheiTest888Request $request AnheiTest888Request
     * @param string[]            $headers map
     * @param RuntimeOptions      $runtime runtime options for this request RuntimeOptions
     *
     * @return AnheiTest888Response AnheiTest888Response
     */
    public function anheiTest888WithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $req = new OpenApiRequest([
            'headers' => $headers,
        ]);
        $params = new Params([
            'action' => 'AnheiTest888',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/anheiTest888',
            'method' => 'POST',
            'authType' => 'Anonymous',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AnheiTest888Response::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary AnheiTest888
     *  *
     * @param AnheiTest888Request $request AnheiTest888Request
     *
     * @return AnheiTest888Response AnheiTest888Response
     */
    public function anheiTest888($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = [];

        return $this->anheiTest888WithOptions($request, $headers, $runtime);
    }

    /**
     * @summary AnheiTestB
     *  *
     * @param AnheiTestBRequest $request AnheiTestBRequest
     * @param string[]          $headers map
     * @param RuntimeOptions    $runtime runtime options for this request RuntimeOptions
     *
     * @return AnheiTestBResponse AnheiTestBResponse
     */
    public function anheiTestBWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $req = new OpenApiRequest([
            'headers' => $headers,
        ]);
        $params = new Params([
            'action' => 'AnheiTestB',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/anheiTestB',
            'method' => 'PUT',
            'authType' => 'Anonymous',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AnheiTestBResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary AnheiTestB
     *  *
     * @param AnheiTestBRequest $request AnheiTestBRequest
     *
     * @return AnheiTestBResponse AnheiTestBResponse
     */
    public function anheiTestB($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = [];

        return $this->anheiTestBWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 暗黑测试
     *  *
     * @param AnheiTestNineRequest $request AnheiTestNineRequest
     * @param string[]             $headers map
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return AnheiTestNineResponse AnheiTestNineResponse
     */
    public function anheiTestNineWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $req = new OpenApiRequest([
            'headers' => $headers,
        ]);
        $params = new Params([
            'action' => 'AnheiTestNine',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/anheiTestNine',
            'method' => 'POST',
            'authType' => 'Anonymous',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AnheiTestNineResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 暗黑测试
     *  *
     * @param AnheiTestNineRequest $request AnheiTestNineRequest
     *
     * @return AnheiTestNineResponse AnheiTestNineResponse
     */
    public function anheiTestNine($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = [];

        return $this->anheiTestNineWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 应用状态管理测试
     *  *
     * @param AppStatusManagerTestRequest $request AppStatusManagerTestRequest
     * @param string[]                    $headers map
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return AppStatusManagerTestResponse AppStatusManagerTestResponse
     */
    public function appStatusManagerTestWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->requestId)) {
            $query['requestId'] = $request->requestId;
        }
        $req = new OpenApiRequest([
            'headers' => $headers,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'AppStatusManagerTest',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/manager/test',
            'method' => 'GET',
            'authType' => 'Anonymous',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AppStatusManagerTestResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 应用状态管理测试
     *  *
     * @param AppStatusManagerTestRequest $request AppStatusManagerTestRequest
     *
     * @return AppStatusManagerTestResponse AppStatusManagerTestResponse
     */
    public function appStatusManagerTest($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = [];

        return $this->appStatusManagerTestWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 能力开放中心录入测试数据
     *  *
     * @param AyunTestRequest $request AyunTestRequest
     * @param string[]        $headers map
     * @param RuntimeOptions  $runtime runtime options for this request RuntimeOptions
     *
     * @return AyunTestResponse AyunTestResponse
     */
    public function ayunTestWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $req = new OpenApiRequest([
            'headers' => $headers,
        ]);
        $params = new Params([
            'action' => 'AyunTest',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/ayun/test',
            'method' => 'GET',
            'authType' => 'Anonymous',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AyunTestResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 能力开放中心录入测试数据
     *  *
     * @param AyunTestRequest $request AyunTestRequest
     *
     * @return AyunTestResponse AyunTestResponse
     */
    public function ayunTest($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = [];

        return $this->ayunTestWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary openAPI录入上线后的测试
     *  *
     * @param AyunTestOnlineRequest $request AyunTestOnlineRequest
     * @param string[]              $headers map
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return AyunTestOnlineResponse AyunTestOnlineResponse
     */
    public function ayunTestOnlineWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $req = new OpenApiRequest([
            'headers' => $headers,
        ]);
        $params = new Params([
            'action' => 'AyunTestOnline',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/ayunTest',
            'method' => 'GET',
            'authType' => 'Anonymous',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AyunTestOnlineResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary openAPI录入上线后的测试
     *  *
     * @param AyunTestOnlineRequest $request AyunTestOnlineRequest
     *
     * @return AyunTestOnlineResponse AyunTestOnlineResponse
     */
    public function ayunTestOnline($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = [];

        return $this->ayunTestOnlineWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建企业智能体应用
     *  *
     * @param CreateAgentRequest $request CreateAgentRequest
     * @param CreateAgentHeaders $headers CreateAgentHeaders
     * @param RuntimeOptions     $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateAgentResponse CreateAgentResponse
     */
    public function createAgentWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->appName)) {
            $body['appName'] = $request->appName;
        }
        if (!Utils::isUnset($request->desc)) {
            $body['desc'] = $request->desc;
        }
        if (!Utils::isUnset($request->previewMediaId)) {
            $body['previewMediaId'] = $request->previewMediaId;
        }
        if (!Utils::isUnset($request->robotMediaId)) {
            $body['robotMediaId'] = $request->robotMediaId;
        }
        if (!Utils::isUnset($request->robotName)) {
            $body['robotName'] = $request->robotName;
        }
        if (!Utils::isUnset($request->userid)) {
            $body['userid'] = $request->userid;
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
            'action' => 'CreateAgent',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/agent/create',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateAgentResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建企业智能体应用
     *  *
     * @param CreateAgentRequest $request CreateAgentRequest
     *
     * @return CreateAgentResponse CreateAgentResponse
     */
    public function createAgent($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateAgentHeaders([]);

        return $this->createAgentWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建Apaas应用
     *  *
     * @param CreateApaasAppRequest $request CreateApaasAppRequest
     * @param CreateApaasAppHeaders $headers CreateApaasAppHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateApaasAppResponse CreateApaasAppResponse
     */
    public function createApaasAppWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->appDesc)) {
            $body['appDesc'] = $request->appDesc;
        }
        if (!Utils::isUnset($request->appIcon)) {
            $body['appIcon'] = $request->appIcon;
        }
        if (!Utils::isUnset($request->appName)) {
            $body['appName'] = $request->appName;
        }
        if (!Utils::isUnset($request->bizAppId)) {
            $body['bizAppId'] = $request->bizAppId;
        }
        if (!Utils::isUnset($request->homepageEditLink)) {
            $body['homepageEditLink'] = $request->homepageEditLink;
        }
        if (!Utils::isUnset($request->homepageLink)) {
            $body['homepageLink'] = $request->homepageLink;
        }
        if (!Utils::isUnset($request->isShortCut)) {
            $body['isShortCut'] = $request->isShortCut;
        }
        if (!Utils::isUnset($request->ompLink)) {
            $body['ompLink'] = $request->ompLink;
        }
        if (!Utils::isUnset($request->opUserId)) {
            $body['opUserId'] = $request->opUserId;
        }
        if (!Utils::isUnset($request->pcHomepageEditLink)) {
            $body['pcHomepageEditLink'] = $request->pcHomepageEditLink;
        }
        if (!Utils::isUnset($request->pcHomepageLink)) {
            $body['pcHomepageLink'] = $request->pcHomepageLink;
        }
        if (!Utils::isUnset($request->templateKey)) {
            $body['templateKey'] = $request->templateKey;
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
            'action' => 'CreateApaasApp',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apaasApps',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateApaasAppResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建Apaas应用
     *  *
     * @param CreateApaasAppRequest $request CreateApaasAppRequest
     *
     * @return CreateApaasAppResponse CreateApaasAppResponse
     */
    public function createApaasApp($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateApaasAppHeaders([]);

        return $this->createApaasAppWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建企业内部应用
     *  *
     * @param CreateInnerAppRequest $request CreateInnerAppRequest
     * @param CreateInnerAppHeaders $headers CreateInnerAppHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateInnerAppResponse CreateInnerAppResponse
     */
    public function createInnerAppWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->desc)) {
            $body['desc'] = $request->desc;
        }
        if (!Utils::isUnset($request->developType)) {
            $body['developType'] = $request->developType;
        }
        if (!Utils::isUnset($request->homepageLink)) {
            $body['homepageLink'] = $request->homepageLink;
        }
        if (!Utils::isUnset($request->icon)) {
            $body['icon'] = $request->icon;
        }
        if (!Utils::isUnset($request->ipWhiteList)) {
            $body['ipWhiteList'] = $request->ipWhiteList;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->ompLink)) {
            $body['ompLink'] = $request->ompLink;
        }
        if (!Utils::isUnset($request->opUnionId)) {
            $body['opUnionId'] = $request->opUnionId;
        }
        if (!Utils::isUnset($request->pcHomepageLink)) {
            $body['pcHomepageLink'] = $request->pcHomepageLink;
        }
        if (!Utils::isUnset($request->scopeType)) {
            $body['scopeType'] = $request->scopeType;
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
            'action' => 'CreateInnerApp',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateInnerAppResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建企业内部应用
     *  *
     * @param CreateInnerAppRequest $request CreateInnerAppRequest
     *
     * @return CreateInnerAppResponse CreateInnerAppResponse
     */
    public function createInnerApp($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateInnerAppHeaders([]);

        return $this->createInnerAppWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 删除应用
     *  *
     * @param DeleteAppRequest $request DeleteAppRequest
     * @param DeleteAppHeaders $headers DeleteAppHeaders
     * @param RuntimeOptions   $runtime runtime options for this request RuntimeOptions
     *
     * @return DeleteAppResponse DeleteAppResponse
     */
    public function deleteAppWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->unifiedAppId)) {
            $body['unifiedAppId'] = $request->unifiedAppId;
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
            'action' => 'DeleteApp',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/app/delete',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DeleteAppResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除应用
     *  *
     * @param DeleteAppRequest $request DeleteAppRequest
     *
     * @return DeleteAppResponse DeleteAppResponse
     */
    public function deleteApp($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteAppHeaders([]);

        return $this->deleteAppWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 删除应用角色
     *  *
     * @param string               $agentId
     * @param string               $roleId
     * @param DeleteAppRoleRequest $request DeleteAppRoleRequest
     * @param DeleteAppRoleHeaders $headers DeleteAppRoleHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return DeleteAppRoleResponse DeleteAppRoleResponse
     */
    public function deleteAppRoleWithOptions($agentId, $roleId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->opUserId)) {
            $query['opUserId'] = $request->opUserId;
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
            'action' => 'DeleteAppRole',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps/' . $agentId . '/roles/' . $roleId . '',
            'method' => 'DELETE',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return DeleteAppRoleResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除应用角色
     *  *
     * @param string               $agentId
     * @param string               $roleId
     * @param DeleteAppRoleRequest $request DeleteAppRoleRequest
     *
     * @return DeleteAppRoleResponse DeleteAppRoleResponse
     */
    public function deleteAppRole($agentId, $roleId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteAppRoleHeaders([]);

        return $this->deleteAppRoleWithOptions($agentId, $roleId, $request, $headers, $runtime);
    }

    /**
     * @summary 删除企业内部应用
     *  *
     * @param string                $agentId
     * @param DeleteInnerAppRequest $request DeleteInnerAppRequest
     * @param DeleteInnerAppHeaders $headers DeleteInnerAppHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return DeleteInnerAppResponse DeleteInnerAppResponse
     */
    public function deleteInnerAppWithOptions($agentId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->opUnionId)) {
            $query['opUnionId'] = $request->opUnionId;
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
            'action' => 'DeleteInnerApp',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps/' . $agentId . '',
            'method' => 'DELETE',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DeleteInnerAppResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除企业内部应用
     *  *
     * @param string                $agentId
     * @param DeleteInnerAppRequest $request DeleteInnerAppRequest
     *
     * @return DeleteInnerAppResponse DeleteInnerAppResponse
     */
    public function deleteInnerApp($agentId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteInnerAppHeaders([]);

        return $this->deleteInnerAppWithOptions($agentId, $request, $headers, $runtime);
    }

    /**
     * @summary 启用机器人
     *  *
     * @param EnableRobotRequest $request EnableRobotRequest
     * @param EnableRobotHeaders $headers EnableRobotHeaders
     * @param RuntimeOptions     $runtime runtime options for this request RuntimeOptions
     *
     * @return EnableRobotResponse EnableRobotResponse
     */
    public function enableRobotWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->unifiedAppId)) {
            $body['unifiedAppId'] = $request->unifiedAppId;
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
            'action' => 'EnableRobot',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/robot/enable',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return EnableRobotResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 启用机器人
     *  *
     * @param EnableRobotRequest $request EnableRobotRequest
     *
     * @return EnableRobotResponse EnableRobotResponse
     */
    public function enableRobot($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new EnableRobotHeaders([]);

        return $this->enableRobotWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询Apaas应用
     *  *
     * @param string             $bizAppId
     * @param GetApaasAppRequest $request  GetApaasAppRequest
     * @param GetApaasAppHeaders $headers  GetApaasAppHeaders
     * @param RuntimeOptions     $runtime  runtime options for this request RuntimeOptions
     *
     * @return GetApaasAppResponse GetApaasAppResponse
     */
    public function getApaasAppWithOptions($bizAppId, $request, $headers, $runtime)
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
            'action' => 'GetApaasApp',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apaasApps/' . $bizAppId . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetApaasAppResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询Apaas应用
     *  *
     * @param string             $bizAppId
     * @param GetApaasAppRequest $request  GetApaasAppRequest
     *
     * @return GetApaasAppResponse GetApaasAppResponse
     */
    public function getApaasApp($bizAppId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetApaasAppHeaders([]);

        return $this->getApaasAppWithOptions($bizAppId, $request, $headers, $runtime);
    }

    /**
     * @summary 获取应用资源用量信息
     *  *
     * @param GetAppResourceUseInfoRequest $request GetAppResourceUseInfoRequest
     * @param GetAppResourceUseInfoHeaders $headers GetAppResourceUseInfoHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return GetAppResourceUseInfoResponse GetAppResourceUseInfoResponse
     */
    public function getAppResourceUseInfoWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->benefitCode)) {
            $query['benefitCode'] = $request->benefitCode;
        }
        if (!Utils::isUnset($request->endTime)) {
            $query['endTime'] = $request->endTime;
        }
        if (!Utils::isUnset($request->periodType)) {
            $query['periodType'] = $request->periodType;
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
            'action' => 'GetAppResourceUseInfo',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/resources/useInfos',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'array',
        ]);

        return GetAppResourceUseInfoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取应用资源用量信息
     *  *
     * @param GetAppResourceUseInfoRequest $request GetAppResourceUseInfoRequest
     *
     * @return GetAppResourceUseInfoResponse GetAppResourceUseInfoResponse
     */
    public function getAppResourceUseInfo($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetAppResourceUseInfoHeaders([]);

        return $this->getAppResourceUseInfoWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询指定角色的角色范围
     *  *
     * @param string                         $agentId
     * @param string                         $roleId
     * @param GetAppRoleScopeByRoleIdRequest $request GetAppRoleScopeByRoleIdRequest
     * @param GetAppRoleScopeByRoleIdHeaders $headers GetAppRoleScopeByRoleIdHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return GetAppRoleScopeByRoleIdResponse GetAppRoleScopeByRoleIdResponse
     */
    public function getAppRoleScopeByRoleIdWithOptions($agentId, $roleId, $request, $headers, $runtime)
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
            'action' => 'GetAppRoleScopeByRoleId',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps/' . $agentId . '/roles/' . $roleId . '/scopes',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return GetAppRoleScopeByRoleIdResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询指定角色的角色范围
     *  *
     * @param string                         $agentId
     * @param string                         $roleId
     * @param GetAppRoleScopeByRoleIdRequest $request GetAppRoleScopeByRoleIdRequest
     *
     * @return GetAppRoleScopeByRoleIdResponse GetAppRoleScopeByRoleIdResponse
     */
    public function getAppRoleScopeByRoleId($agentId, $roleId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetAppRoleScopeByRoleIdHeaders([]);

        return $this->getAppRoleScopeByRoleIdWithOptions($agentId, $roleId, $request, $headers, $runtime);
    }

    /**
     * @summary 获取企业内部应用
     *  *
     * @param string             $agentId
     * @param GetInnerAppRequest $request GetInnerAppRequest
     * @param GetInnerAppHeaders $headers GetInnerAppHeaders
     * @param RuntimeOptions     $runtime runtime options for this request RuntimeOptions
     *
     * @return GetInnerAppResponse GetInnerAppResponse
     */
    public function getInnerAppWithOptions($agentId, $request, $headers, $runtime)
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
            'action' => 'GetInnerApp',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps/inner/' . $agentId . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetInnerAppResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取企业内部应用
     *  *
     * @param string             $agentId
     * @param GetInnerAppRequest $request GetInnerAppRequest
     *
     * @return GetInnerAppResponse GetInnerAppResponse
     */
    public function getInnerApp($agentId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetInnerAppHeaders([]);

        return $this->getInnerAppWithOptions($agentId, $request, $headers, $runtime);
    }

    /**
     * @summary 获取企业内部应用信息
     *  *
     * @param string                 $agentId
     * @param GetInnerAppInfoRequest $request GetInnerAppInfoRequest
     * @param GetInnerAppInfoHeaders $headers GetInnerAppInfoHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return GetInnerAppInfoResponse GetInnerAppInfoResponse
     */
    public function getInnerAppInfoWithOptions($agentId, $request, $headers, $runtime)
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
            'action' => 'GetInnerAppInfo',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps/innerapps/' . $agentId . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetInnerAppInfoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取企业内部应用信息
     *  *
     * @param string                 $agentId
     * @param GetInnerAppInfoRequest $request GetInnerAppInfoRequest
     *
     * @return GetInnerAppInfoResponse GetInnerAppInfoResponse
     */
    public function getInnerAppInfo($agentId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetInnerAppInfoHeaders([]);

        return $this->getInnerAppInfoWithOptions($agentId, $request, $headers, $runtime);
    }

    /**
     * @summary 获取企业应用的可使用范围
     *  *
     * @param string                  $agentId
     * @param GetMicroAppScopeRequest $request GetMicroAppScopeRequest
     * @param GetMicroAppScopeHeaders $headers GetMicroAppScopeHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return GetMicroAppScopeResponse GetMicroAppScopeResponse
     */
    public function getMicroAppScopeWithOptions($agentId, $request, $headers, $runtime)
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
            'action' => 'GetMicroAppScope',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps/' . $agentId . '/scopes',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetMicroAppScopeResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取企业应用的可使用范围
     *  *
     * @param string                  $agentId
     * @param GetMicroAppScopeRequest $request GetMicroAppScopeRequest
     *
     * @return GetMicroAppScopeResponse GetMicroAppScopeResponse
     */
    public function getMicroAppScope($agentId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetMicroAppScopeHeaders([]);

        return $this->getMicroAppScopeWithOptions($agentId, $request, $headers, $runtime);
    }

    /**
     * @summary 获取用户对应用的管理权限
     *  *
     * @param string                       $agentId
     * @param string                       $userId
     * @param GetMicroAppUserAccessRequest $request GetMicroAppUserAccessRequest
     * @param GetMicroAppUserAccessHeaders $headers GetMicroAppUserAccessHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return GetMicroAppUserAccessResponse GetMicroAppUserAccessResponse
     */
    public function getMicroAppUserAccessWithOptions($agentId, $userId, $request, $headers, $runtime)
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
            'action' => 'GetMicroAppUserAccess',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps/' . $agentId . '/users/' . $userId . '/adminAccess',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetMicroAppUserAccessResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取用户对应用的管理权限
     *  *
     * @param string                       $agentId
     * @param string                       $userId
     * @param GetMicroAppUserAccessRequest $request GetMicroAppUserAccessRequest
     *
     * @return GetMicroAppUserAccessResponse GetMicroAppUserAccessResponse
     */
    public function getMicroAppUserAccess($agentId, $userId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetMicroAppUserAccessHeaders([]);

        return $this->getMicroAppUserAccessWithOptions($agentId, $userId, $request, $headers, $runtime);
    }

    /**
     * @summary 查询企业内部应用审核详情
     *  *
     * @param GetPublishAuditRequest $request GetPublishAuditRequest
     * @param GetPublishAuditHeaders $headers GetPublishAuditHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return GetPublishAuditResponse GetPublishAuditResponse
     */
    public function getPublishAuditWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->auditId)) {
            $body['auditId'] = $request->auditId;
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
            'action' => 'GetPublishAudit',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/enterpriseSelfBuiltPublishAudit/detail',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetPublishAuditResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询企业内部应用审核详情
     *  *
     * @param GetPublishAuditRequest $request GetPublishAuditRequest
     *
     * @return GetPublishAuditResponse GetPublishAuditResponse
     */
    public function getPublishAudit($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetPublishAuditHeaders([]);

        return $this->getPublishAuditWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 用户是否拥有开发者权限
     *  *
     * @param string                     $userId
     * @param GetUserAppDevAccessRequest $request GetUserAppDevAccessRequest
     * @param GetUserAppDevAccessHeaders $headers GetUserAppDevAccessHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return GetUserAppDevAccessResponse GetUserAppDevAccessResponse
     */
    public function getUserAppDevAccessWithOptions($userId, $request, $headers, $runtime)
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
            'action' => 'GetUserAppDevAccess',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/users/' . $userId . '/devAccesses',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetUserAppDevAccessResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 用户是否拥有开发者权限
     *  *
     * @param string                     $userId
     * @param GetUserAppDevAccessRequest $request GetUserAppDevAccessRequest
     *
     * @return GetUserAppDevAccessResponse GetUserAppDevAccessResponse
     */
    public function getUserAppDevAccess($userId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetUserAppDevAccessHeaders([]);

        return $this->getUserAppDevAccessWithOptions($userId, $request, $headers, $runtime);
    }

    /**
     * @summary 获取版本-仅用于测试
     *  *
     * @param GetVersionInfoRequest $request GetVersionInfoRequest
     * @param string[]              $headers map
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return GetVersionInfoResponse GetVersionInfoResponse
     */
    public function getVersionInfoWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->unifiedAppId)) {
            $query['unifiedAppId'] = $request->unifiedAppId;
        }
        if (!Utils::isUnset($request->versionId)) {
            $query['versionId'] = $request->versionId;
        }
        $req = new OpenApiRequest([
            'headers' => $headers,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'GetVersionInfo',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/getVersionInfo',
            'method' => 'GET',
            'authType' => 'Anonymous',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetVersionInfoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取版本-仅用于测试
     *  *
     * @param GetVersionInfoRequest $request GetVersionInfoRequest
     *
     * @return GetVersionInfoResponse GetVersionInfoResponse
     */
    public function getVersionInfo($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = [];

        return $this->getVersionInfoWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 停用应用
     *  *
     * @param InactiveAppRequest $request InactiveAppRequest
     * @param InactiveAppHeaders $headers InactiveAppHeaders
     * @param RuntimeOptions     $runtime runtime options for this request RuntimeOptions
     *
     * @return InactiveAppResponse InactiveAppResponse
     */
    public function inactiveAppWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->unifiedAppId)) {
            $body['unifiedAppId'] = $request->unifiedAppId;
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
            'action' => 'InactiveApp',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/app/inactive',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return InactiveAppResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 停用应用
     *  *
     * @param InactiveAppRequest $request InactiveAppRequest
     *
     * @return InactiveAppResponse InactiveAppResponse
     */
    public function inactiveApp($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new InactiveAppHeaders([]);

        return $this->inactiveAppWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 判断人员是否在应用的可见范围内
     *  *
     * @param IsOrgMicroAppVisibleByUserIdRequest $request IsOrgMicroAppVisibleByUserIdRequest
     * @param IsOrgMicroAppVisibleByUserIdHeaders $headers IsOrgMicroAppVisibleByUserIdHeaders
     * @param RuntimeOptions                      $runtime runtime options for this request RuntimeOptions
     *
     * @return IsOrgMicroAppVisibleByUserIdResponse IsOrgMicroAppVisibleByUserIdResponse
     */
    public function isOrgMicroAppVisibleByUserIdWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->appId)) {
            $body['appId'] = $request->appId;
        }
        if (!Utils::isUnset($request->id)) {
            $body['id'] = $request->id;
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
            'action' => 'IsOrgMicroAppVisibleByUserId',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/visibleScopes/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return IsOrgMicroAppVisibleByUserIdResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 判断人员是否在应用的可见范围内
     *  *
     * @param IsOrgMicroAppVisibleByUserIdRequest $request IsOrgMicroAppVisibleByUserIdRequest
     *
     * @return IsOrgMicroAppVisibleByUserIdResponse IsOrgMicroAppVisibleByUserIdResponse
     */
    public function isOrgMicroAppVisibleByUserId($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new IsOrgMicroAppVisibleByUserIdHeaders([]);

        return $this->isOrgMicroAppVisibleByUserIdWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取企业所有应用列表
     *  *
     * @param ListAllAppRequest $request ListAllAppRequest
     * @param ListAllAppHeaders $headers ListAllAppHeaders
     * @param RuntimeOptions    $runtime runtime options for this request RuntimeOptions
     *
     * @return ListAllAppResponse ListAllAppResponse
     */
    public function listAllAppWithOptions($request, $headers, $runtime)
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
            'action' => 'ListAllApp',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/allApps',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListAllAppResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取企业所有应用列表
     *  *
     * @param ListAllAppRequest $request ListAllAppRequest
     *
     * @return ListAllAppResponse ListAllAppResponse
     */
    public function listAllApp($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListAllAppHeaders([]);

        return $this->listAllAppWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取企业所有内部应用列表
     *  *
     * @param ListAllInnerAppsRequest $request ListAllInnerAppsRequest
     * @param ListAllInnerAppsHeaders $headers ListAllInnerAppsHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return ListAllInnerAppsResponse ListAllInnerAppsResponse
     */
    public function listAllInnerAppsWithOptions($request, $headers, $runtime)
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
            'action' => 'ListAllInnerApps',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/allInnerApps',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListAllInnerAppsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取企业所有内部应用列表
     *  *
     * @param ListAllInnerAppsRequest $request ListAllInnerAppsRequest
     *
     * @return ListAllInnerAppsResponse ListAllInnerAppsResponse
     */
    public function listAllInnerApps($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListAllInnerAppsHeaders([]);

        return $this->listAllInnerAppsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取单个企业应用信息
     *  *
     * @param ListAppByClientIdRequest $request ListAppByClientIdRequest
     * @param ListAppByClientIdHeaders $headers ListAppByClientIdHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return ListAppByClientIdResponse ListAppByClientIdResponse
     */
    public function listAppByClientIdWithOptions($request, $headers, $runtime)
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
            'action' => 'ListAppByClientId',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/app/detail',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListAppByClientIdResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取单个企业应用信息
     *  *
     * @param ListAppByClientIdRequest $request ListAppByClientIdRequest
     *
     * @return ListAppByClientIdResponse ListAppByClientIdResponse
     */
    public function listAppByClientId($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListAppByClientIdHeaders([]);

        return $this->listAppByClientIdWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询应用已开通的权限
     *  *
     * @param ListAppPermissionsRequest $request ListAppPermissionsRequest
     * @param ListAppPermissionsHeaders $headers ListAppPermissionsHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return ListAppPermissionsResponse ListAppPermissionsResponse
     */
    public function listAppPermissionsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->unifiedAppId)) {
            $query['unifiedAppId'] = $request->unifiedAppId;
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
            'action' => 'ListAppPermissions',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/selfPermissions',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListAppPermissionsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询应用已开通的权限
     *  *
     * @param ListAppPermissionsRequest $request ListAppPermissionsRequest
     *
     * @return ListAppPermissionsResponse ListAppPermissionsResponse
     */
    public function listAppPermissions($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListAppPermissionsHeaders([]);

        return $this->listAppPermissionsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取企业应用的角色完整信息
     *  *
     * @param string                   $agentId
     * @param ListAppRoleScopesRequest $request ListAppRoleScopesRequest
     * @param ListAppRoleScopesHeaders $headers ListAppRoleScopesHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return ListAppRoleScopesResponse ListAppRoleScopesResponse
     */
    public function listAppRoleScopesWithOptions($agentId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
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
            'action' => 'ListAppRoleScopes',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps/' . $agentId . '/roles',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return ListAppRoleScopesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取企业应用的角色完整信息
     *  *
     * @param string                   $agentId
     * @param ListAppRoleScopesRequest $request ListAppRoleScopesRequest
     *
     * @return ListAppRoleScopesResponse ListAppRoleScopesResponse
     */
    public function listAppRoleScopes($agentId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListAppRoleScopesHeaders([]);

        return $this->listAppRoleScopesWithOptions($agentId, $request, $headers, $runtime);
    }

    /**
     * @summary 列出企业内部H5应用
     *  *
     * @param ListInnerAppRequest $request ListInnerAppRequest
     * @param ListInnerAppHeaders $headers ListInnerAppHeaders
     * @param RuntimeOptions      $runtime runtime options for this request RuntimeOptions
     *
     * @return ListInnerAppResponse ListInnerAppResponse
     */
    public function listInnerAppWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->ecologicalCorpId)) {
            $query['ecologicalCorpId'] = $request->ecologicalCorpId;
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
            'action' => 'ListInnerApp',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListInnerAppResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 列出企业内部H5应用
     *  *
     * @param ListInnerAppRequest $request ListInnerAppRequest
     *
     * @return ListInnerAppResponse ListInnerAppResponse
     */
    public function listInnerApp($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListInnerAppHeaders([]);

        return $this->listInnerAppWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取企业内部小程序的版本列表
     *  *
     * @param string                     $agentId
     * @param ListInnerAppVersionRequest $request ListInnerAppVersionRequest
     * @param ListInnerAppVersionHeaders $headers ListInnerAppVersionHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return ListInnerAppVersionResponse ListInnerAppVersionResponse
     */
    public function listInnerAppVersionWithOptions($agentId, $request, $headers, $runtime)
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
            'action' => 'ListInnerAppVersion',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/innerMiniApps/' . $agentId . '/versions',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListInnerAppVersionResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取企业内部小程序的版本列表
     *  *
     * @param string                     $agentId
     * @param ListInnerAppVersionRequest $request ListInnerAppVersionRequest
     *
     * @return ListInnerAppVersionResponse ListInnerAppVersionResponse
     */
    public function listInnerAppVersion($agentId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListInnerAppVersionHeaders([]);

        return $this->listInnerAppVersionWithOptions($agentId, $request, $headers, $runtime);
    }

    /**
     * @summary 获取企业内部网页应用列表
     *  *
     * @param ListInnerWebAppsRequest $request ListInnerWebAppsRequest
     * @param ListInnerWebAppsHeaders $headers ListInnerWebAppsHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return ListInnerWebAppsResponse ListInnerWebAppsResponse
     */
    public function listInnerWebAppsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->appType)) {
            $query['app_type'] = $request->appType;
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
            'action' => 'ListInnerWebApps',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/innerWebApps',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListInnerWebAppsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取企业内部网页应用列表
     *  *
     * @param ListInnerWebAppsRequest $request ListInnerWebAppsRequest
     *
     * @return ListInnerWebAppsResponse ListInnerWebAppsResponse
     */
    public function listInnerWebApps($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListInnerWebAppsHeaders([]);

        return $this->listInnerWebAppsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分页查询待审核发布审核单
     *  *
     * @param ListPendingPublishAuditsRequest $request ListPendingPublishAuditsRequest
     * @param ListPendingPublishAuditsHeaders $headers ListPendingPublishAuditsHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return ListPendingPublishAuditsResponse ListPendingPublishAuditsResponse
     */
    public function listPendingPublishAuditsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->pageSize)) {
            $body['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->pageToken)) {
            $body['pageToken'] = $request->pageToken;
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
            'action' => 'ListPendingPublishAudits',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/enterpriseSelfBuiltPublishAudit/pendingList',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListPendingPublishAuditsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分页查询待审核发布审核单
     *  *
     * @param ListPendingPublishAuditsRequest $request ListPendingPublishAuditsRequest
     *
     * @return ListPendingPublishAuditsResponse ListPendingPublishAuditsResponse
     */
    public function listPendingPublishAudits($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListPendingPublishAuditsHeaders([]);

        return $this->listPendingPublishAuditsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取用户在应用中的角色信息列表
     *  *
     * @param string                    $agentId
     * @param string                    $userId
     * @param ListRoleInfoByUserRequest $request ListRoleInfoByUserRequest
     * @param ListRoleInfoByUserHeaders $headers ListRoleInfoByUserHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return ListRoleInfoByUserResponse ListRoleInfoByUserResponse
     */
    public function listRoleInfoByUserWithOptions($agentId, $userId, $request, $headers, $runtime)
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
            'action' => 'ListRoleInfoByUser',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps/' . $agentId . '/users/' . $userId . '/roles',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return ListRoleInfoByUserResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取用户在应用中的角色信息列表
     *  *
     * @param string                    $agentId
     * @param string                    $userId
     * @param ListRoleInfoByUserRequest $request ListRoleInfoByUserRequest
     *
     * @return ListRoleInfoByUserResponse ListRoleInfoByUserResponse
     */
    public function listRoleInfoByUser($agentId, $userId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListRoleInfoByUserHeaders([]);

        return $this->listRoleInfoByUserWithOptions($agentId, $userId, $request, $headers, $runtime);
    }

    /**
     * @summary 列出用户可见的企业应用
     *  *
     * @param string                    $userId
     * @param ListUserVilebleAppRequest $request ListUserVilebleAppRequest
     * @param ListUserVilebleAppHeaders $headers ListUserVilebleAppHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return ListUserVilebleAppResponse ListUserVilebleAppResponse
     */
    public function listUserVilebleAppWithOptions($userId, $request, $headers, $runtime)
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
            'action' => 'ListUserVilebleApp',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/users/' . $userId . '/apps',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListUserVilebleAppResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 列出用户可见的企业应用
     *  *
     * @param string                    $userId
     * @param ListUserVilebleAppRequest $request ListUserVilebleAppRequest
     *
     * @return ListUserVilebleAppResponse ListUserVilebleAppResponse
     */
    public function listUserVilebleApp($userId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListUserVilebleAppHeaders([]);

        return $this->listUserVilebleAppWithOptions($userId, $request, $headers, $runtime);
    }

    /**
     * @summary 停用机器人
     *  *
     * @param OfflineRobotRequest $request OfflineRobotRequest
     * @param OfflineRobotHeaders $headers OfflineRobotHeaders
     * @param RuntimeOptions      $runtime runtime options for this request RuntimeOptions
     *
     * @return OfflineRobotResponse OfflineRobotResponse
     */
    public function offlineRobotWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->unifiedAppId)) {
            $query['unifiedAppId'] = $request->unifiedAppId;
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
            'action' => 'OfflineRobot',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/robot/offline',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return OfflineRobotResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 停用机器人
     *  *
     * @param OfflineRobotRequest $request OfflineRobotRequest
     *
     * @return OfflineRobotResponse OfflineRobotResponse
     */
    public function offlineRobot($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new OfflineRobotHeaders([]);

        return $this->offlineRobotWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取企业内部小程序历史版本列表
     *  *
     * @param string                            $agentId
     * @param PageInnerAppHistoryVersionRequest $request PageInnerAppHistoryVersionRequest
     * @param PageInnerAppHistoryVersionHeaders $headers PageInnerAppHistoryVersionHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return PageInnerAppHistoryVersionResponse PageInnerAppHistoryVersionResponse
     */
    public function pageInnerAppHistoryVersionWithOptions($agentId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->pageNumber)) {
            $query['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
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
            'action' => 'PageInnerAppHistoryVersion',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/innerMiniApps/' . $agentId . '/historyVersions',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return PageInnerAppHistoryVersionResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取企业内部小程序历史版本列表
     *  *
     * @param string                            $agentId
     * @param PageInnerAppHistoryVersionRequest $request PageInnerAppHistoryVersionRequest
     *
     * @return PageInnerAppHistoryVersionResponse PageInnerAppHistoryVersionResponse
     */
    public function pageInnerAppHistoryVersion($agentId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new PageInnerAppHistoryVersionHeaders([]);

        return $this->pageInnerAppHistoryVersionWithOptions($agentId, $request, $headers, $runtime);
    }

    /**
     * @summary 发布企业内部小程序版本
     *  *
     * @param string                        $agentId
     * @param PublishInnerAppVersionRequest $request PublishInnerAppVersionRequest
     * @param PublishInnerAppVersionHeaders $headers PublishInnerAppVersionHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return PublishInnerAppVersionResponse PublishInnerAppVersionResponse
     */
    public function publishInnerAppVersionWithOptions($agentId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->appVersionId)) {
            $body['appVersionId'] = $request->appVersionId;
        }
        if (!Utils::isUnset($request->miniAppOnPc)) {
            $body['miniAppOnPc'] = $request->miniAppOnPc;
        }
        if (!Utils::isUnset($request->opUnionId)) {
            $body['opUnionId'] = $request->opUnionId;
        }
        if (!Utils::isUnset($request->publishType)) {
            $body['publishType'] = $request->publishType;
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
            'action' => 'PublishInnerAppVersion',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/innerMiniApps/' . $agentId . '/versions/publish',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return PublishInnerAppVersionResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 发布企业内部小程序版本
     *  *
     * @param string                        $agentId
     * @param PublishInnerAppVersionRequest $request PublishInnerAppVersionRequest
     *
     * @return PublishInnerAppVersionResponse PublishInnerAppVersionResponse
     */
    public function publishInnerAppVersion($agentId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new PublishInnerAppVersionHeaders([]);

        return $this->publishInnerAppVersionWithOptions($agentId, $request, $headers, $runtime);
    }

    /**
     * @summary 查询创建企业自建Agent任务进度
     *  *
     * @param QueryCreateEnterpriseAgentRequest $request QueryCreateEnterpriseAgentRequest
     * @param QueryCreateEnterpriseAgentHeaders $headers QueryCreateEnterpriseAgentHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryCreateEnterpriseAgentResponse QueryCreateEnterpriseAgentResponse
     */
    public function queryCreateEnterpriseAgentWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->taskId)) {
            $body['taskId'] = $request->taskId;
        }
        if (!Utils::isUnset($request->userid)) {
            $body['userid'] = $request->userid;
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
            'action' => 'QueryCreateEnterpriseAgent',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/agent/create/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryCreateEnterpriseAgentResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询创建企业自建Agent任务进度
     *  *
     * @param QueryCreateEnterpriseAgentRequest $request QueryCreateEnterpriseAgentRequest
     *
     * @return QueryCreateEnterpriseAgentResponse QueryCreateEnterpriseAgentResponse
     */
    public function queryCreateEnterpriseAgent($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryCreateEnterpriseAgentHeaders([]);

        return $this->queryCreateEnterpriseAgentWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 重设角色范围
     *  *
     * @param string                            $agentId
     * @param string                            $roleId
     * @param RebuildRoleScopeForAppRoleRequest $request RebuildRoleScopeForAppRoleRequest
     * @param RebuildRoleScopeForAppRoleHeaders $headers RebuildRoleScopeForAppRoleHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return RebuildRoleScopeForAppRoleResponse RebuildRoleScopeForAppRoleResponse
     */
    public function rebuildRoleScopeForAppRoleWithOptions($agentId, $roleId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->deptIdList)) {
            $body['deptIdList'] = $request->deptIdList;
        }
        if (!Utils::isUnset($request->opUserId)) {
            $body['opUserId'] = $request->opUserId;
        }
        if (!Utils::isUnset($request->scopeType)) {
            $body['scopeType'] = $request->scopeType;
        }
        if (!Utils::isUnset($request->scopeVersion)) {
            $body['scopeVersion'] = $request->scopeVersion;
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
            'action' => 'RebuildRoleScopeForAppRole',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps/' . $agentId . '/roles/' . $roleId . '/scopes/rebuild',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return RebuildRoleScopeForAppRoleResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 重设角色范围
     *  *
     * @param string                            $agentId
     * @param string                            $roleId
     * @param RebuildRoleScopeForAppRoleRequest $request RebuildRoleScopeForAppRoleRequest
     *
     * @return RebuildRoleScopeForAppRoleResponse RebuildRoleScopeForAppRoleResponse
     */
    public function rebuildRoleScopeForAppRole($agentId, $roleId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new RebuildRoleScopeForAppRoleHeaders([]);

        return $this->rebuildRoleScopeForAppRoleWithOptions($agentId, $roleId, $request, $headers, $runtime);
    }

    /**
     * @summary 注册自定义应用角色
     *  *
     * @param string                       $agentId
     * @param RegisterCustomAppRoleRequest $request RegisterCustomAppRoleRequest
     * @param RegisterCustomAppRoleHeaders $headers RegisterCustomAppRoleHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return RegisterCustomAppRoleResponse RegisterCustomAppRoleResponse
     */
    public function registerCustomAppRoleWithOptions($agentId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->canManageRole)) {
            $body['canManageRole'] = $request->canManageRole;
        }
        if (!Utils::isUnset($request->opUserId)) {
            $body['opUserId'] = $request->opUserId;
        }
        if (!Utils::isUnset($request->roleName)) {
            $body['roleName'] = $request->roleName;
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
            'action' => 'RegisterCustomAppRole',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps/' . $agentId . '/roles',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return RegisterCustomAppRoleResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 注册自定义应用角色
     *  *
     * @param string                       $agentId
     * @param RegisterCustomAppRoleRequest $request RegisterCustomAppRoleRequest
     *
     * @return RegisterCustomAppRoleResponse RegisterCustomAppRoleResponse
     */
    public function registerCustomAppRole($agentId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new RegisterCustomAppRoleHeaders([]);

        return $this->registerCustomAppRoleWithOptions($agentId, $request, $headers, $runtime);
    }

    /**
     * @summary 删除apaas应用
     *  *
     * @param RemoveApaasAppRequest $request RemoveApaasAppRequest
     * @param RemoveApaasAppHeaders $headers RemoveApaasAppHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return RemoveApaasAppResponse RemoveApaasAppResponse
     */
    public function removeApaasAppWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->bizAppId)) {
            $body['bizAppId'] = $request->bizAppId;
        }
        if (!Utils::isUnset($request->opUserId)) {
            $body['opUserId'] = $request->opUserId;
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
            'action' => 'RemoveApaasApp',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apaasApps/remove',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return RemoveApaasAppResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除apaas应用
     *  *
     * @param RemoveApaasAppRequest $request RemoveApaasAppRequest
     *
     * @return RemoveApaasAppResponse RemoveApaasAppResponse
     */
    public function removeApaasApp($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new RemoveApaasAppHeaders([]);

        return $this->removeApaasAppWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 删除指定角色下的成员
     *  *
     * @param string                        $agentId
     * @param string                        $roleId
     * @param RemoveMemberForAppRoleRequest $request RemoveMemberForAppRoleRequest
     * @param RemoveMemberForAppRoleHeaders $headers RemoveMemberForAppRoleHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return RemoveMemberForAppRoleResponse RemoveMemberForAppRoleResponse
     */
    public function removeMemberForAppRoleWithOptions($agentId, $roleId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->deptIdList)) {
            $body['deptIdList'] = $request->deptIdList;
        }
        if (!Utils::isUnset($request->opUserId)) {
            $body['opUserId'] = $request->opUserId;
        }
        if (!Utils::isUnset($request->scopeVersion)) {
            $body['scopeVersion'] = $request->scopeVersion;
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
            'action' => 'RemoveMemberForAppRole',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps/' . $agentId . '/roles/' . $roleId . '/members/batchRemove',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return RemoveMemberForAppRoleResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除指定角色下的成员
     *  *
     * @param string                        $agentId
     * @param string                        $roleId
     * @param RemoveMemberForAppRoleRequest $request RemoveMemberForAppRoleRequest
     *
     * @return RemoveMemberForAppRoleResponse RemoveMemberForAppRoleResponse
     */
    public function removeMemberForAppRole($agentId, $roleId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new RemoveMemberForAppRoleHeaders([]);

        return $this->removeMemberForAppRoleWithOptions($agentId, $roleId, $request, $headers, $runtime);
    }

    /**
     * @summary 回滚企业内部小程序版本
     *  *
     * @param string                         $agentId
     * @param RollbackInnerAppVersionRequest $request RollbackInnerAppVersionRequest
     * @param RollbackInnerAppVersionHeaders $headers RollbackInnerAppVersionHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return RollbackInnerAppVersionResponse RollbackInnerAppVersionResponse
     */
    public function rollbackInnerAppVersionWithOptions($agentId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->appVersionId)) {
            $body['appVersionId'] = $request->appVersionId;
        }
        if (!Utils::isUnset($request->opUnionId)) {
            $body['opUnionId'] = $request->opUnionId;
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
            'action' => 'RollbackInnerAppVersion',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/innerMiniApps/' . $agentId . '/versions/rollback',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return RollbackInnerAppVersionResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 回滚企业内部小程序版本
     *  *
     * @param string                         $agentId
     * @param RollbackInnerAppVersionRequest $request RollbackInnerAppVersionRequest
     *
     * @return RollbackInnerAppVersionResponse RollbackInnerAppVersionResponse
     */
    public function rollbackInnerAppVersion($agentId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new RollbackInnerAppVersionHeaders([]);

        return $this->rollbackInnerAppVersionWithOptions($agentId, $request, $headers, $runtime);
    }

    /**
     * @summary 设置企业应用的可使用范围
     *  *
     * @param string                  $agentId
     * @param SetMicroAppScopeRequest $request SetMicroAppScopeRequest
     * @param SetMicroAppScopeHeaders $headers SetMicroAppScopeHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return SetMicroAppScopeResponse SetMicroAppScopeResponse
     */
    public function setMicroAppScopeWithOptions($agentId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->addDeptIds)) {
            $body['addDeptIds'] = $request->addDeptIds;
        }
        if (!Utils::isUnset($request->addRoleIds)) {
            $body['addRoleIds'] = $request->addRoleIds;
        }
        if (!Utils::isUnset($request->addUserIds)) {
            $body['addUserIds'] = $request->addUserIds;
        }
        if (!Utils::isUnset($request->delDeptIds)) {
            $body['delDeptIds'] = $request->delDeptIds;
        }
        if (!Utils::isUnset($request->delRoleIds)) {
            $body['delRoleIds'] = $request->delRoleIds;
        }
        if (!Utils::isUnset($request->delUserIds)) {
            $body['delUserIds'] = $request->delUserIds;
        }
        if (!Utils::isUnset($request->onlyAdminVisible)) {
            $body['onlyAdminVisible'] = $request->onlyAdminVisible;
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
            'action' => 'SetMicroAppScope',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps/' . $agentId . '/scopes',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SetMicroAppScopeResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 设置企业应用的可使用范围
     *  *
     * @param string                  $agentId
     * @param SetMicroAppScopeRequest $request SetMicroAppScopeRequest
     *
     * @return SetMicroAppScopeResponse SetMicroAppScopeResponse
     */
    public function setMicroAppScope($agentId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SetMicroAppScopeHeaders([]);

        return $this->setMicroAppScopeWithOptions($agentId, $request, $headers, $runtime);
    }

    /**
     * @summary 提交创建企业自建Agent
     *  *
     * @param SubmitCreateEnterpriseAgentRequest $request SubmitCreateEnterpriseAgentRequest
     * @param SubmitCreateEnterpriseAgentHeaders $headers SubmitCreateEnterpriseAgentHeaders
     * @param RuntimeOptions                     $runtime runtime options for this request RuntimeOptions
     *
     * @return SubmitCreateEnterpriseAgentResponse SubmitCreateEnterpriseAgentResponse
     */
    public function submitCreateEnterpriseAgentWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->appName)) {
            $body['appName'] = $request->appName;
        }
        if (!Utils::isUnset($request->desc)) {
            $body['desc'] = $request->desc;
        }
        if (!Utils::isUnset($request->previewMediaId)) {
            $body['previewMediaId'] = $request->previewMediaId;
        }
        if (!Utils::isUnset($request->robotMediaId)) {
            $body['robotMediaId'] = $request->robotMediaId;
        }
        if (!Utils::isUnset($request->robotName)) {
            $body['robotName'] = $request->robotName;
        }
        if (!Utils::isUnset($request->taskId)) {
            $body['taskId'] = $request->taskId;
        }
        if (!Utils::isUnset($request->userid)) {
            $body['userid'] = $request->userid;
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
            'action' => 'SubmitCreateEnterpriseAgent',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/enterpriseAgent/submit',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SubmitCreateEnterpriseAgentResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 提交创建企业自建Agent
     *  *
     * @param SubmitCreateEnterpriseAgentRequest $request SubmitCreateEnterpriseAgentRequest
     *
     * @return SubmitCreateEnterpriseAgentResponse SubmitCreateEnterpriseAgentResponse
     */
    public function submitCreateEnterpriseAgent($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SubmitCreateEnterpriseAgentHeaders([]);

        return $this->submitCreateEnterpriseAgentWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新apaas应用
     *  *
     * @param UpdateApaasAppRequest $request UpdateApaasAppRequest
     * @param UpdateApaasAppHeaders $headers UpdateApaasAppHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateApaasAppResponse UpdateApaasAppResponse
     */
    public function updateApaasAppWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->appIcon)) {
            $body['appIcon'] = $request->appIcon;
        }
        if (!Utils::isUnset($request->appName)) {
            $body['appName'] = $request->appName;
        }
        if (!Utils::isUnset($request->appStatus)) {
            $body['appStatus'] = $request->appStatus;
        }
        if (!Utils::isUnset($request->bizAppId)) {
            $body['bizAppId'] = $request->bizAppId;
        }
        if (!Utils::isUnset($request->opUserId)) {
            $body['opUserId'] = $request->opUserId;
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
            'action' => 'UpdateApaasApp',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apaasApps',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateApaasAppResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新apaas应用
     *  *
     * @param UpdateApaasAppRequest $request UpdateApaasAppRequest
     *
     * @return UpdateApaasAppResponse UpdateApaasAppResponse
     */
    public function updateApaasApp($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateApaasAppHeaders([]);

        return $this->updateApaasAppWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新应用角色信息
     *  *
     * @param string                   $agentId
     * @param string                   $roleId
     * @param UpdateAppRoleInfoRequest $request UpdateAppRoleInfoRequest
     * @param UpdateAppRoleInfoHeaders $headers UpdateAppRoleInfoHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateAppRoleInfoResponse UpdateAppRoleInfoResponse
     */
    public function updateAppRoleInfoWithOptions($agentId, $roleId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->canManageRole)) {
            $body['canManageRole'] = $request->canManageRole;
        }
        if (!Utils::isUnset($request->newRoleName)) {
            $body['newRoleName'] = $request->newRoleName;
        }
        if (!Utils::isUnset($request->opUserId)) {
            $body['opUserId'] = $request->opUserId;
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
            'action' => 'UpdateAppRoleInfo',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps/' . $agentId . '/roles/' . $roleId . '',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return UpdateAppRoleInfoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新应用角色信息
     *  *
     * @param string                   $agentId
     * @param string                   $roleId
     * @param UpdateAppRoleInfoRequest $request UpdateAppRoleInfoRequest
     *
     * @return UpdateAppRoleInfoResponse UpdateAppRoleInfoResponse
     */
    public function updateAppRoleInfo($agentId, $roleId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateAppRoleInfoHeaders([]);

        return $this->updateAppRoleInfoWithOptions($agentId, $roleId, $request, $headers, $runtime);
    }

    /**
     * @summary 更新企业内部应用
     *  *
     * @param string                $agentId
     * @param UpdateInnerAppRequest $request UpdateInnerAppRequest
     * @param UpdateInnerAppHeaders $headers UpdateInnerAppHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateInnerAppResponse UpdateInnerAppResponse
     */
    public function updateInnerAppWithOptions($agentId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->desc)) {
            $body['desc'] = $request->desc;
        }
        if (!Utils::isUnset($request->homepageLink)) {
            $body['homepageLink'] = $request->homepageLink;
        }
        if (!Utils::isUnset($request->icon)) {
            $body['icon'] = $request->icon;
        }
        if (!Utils::isUnset($request->ipWhiteList)) {
            $body['ipWhiteList'] = $request->ipWhiteList;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->ompLink)) {
            $body['ompLink'] = $request->ompLink;
        }
        if (!Utils::isUnset($request->opUnionId)) {
            $body['opUnionId'] = $request->opUnionId;
        }
        if (!Utils::isUnset($request->pcHomepageLink)) {
            $body['pcHomepageLink'] = $request->pcHomepageLink;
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
            'action' => 'UpdateInnerApp',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/apps/' . $agentId . '',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateInnerAppResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新企业内部应用
     *  *
     * @param string                $agentId
     * @param UpdateInnerAppRequest $request UpdateInnerAppRequest
     *
     * @return UpdateInnerAppResponse UpdateInnerAppResponse
     */
    public function updateInnerApp($agentId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateInnerAppHeaders([]);

        return $this->updateInnerAppWithOptions($agentId, $request, $headers, $runtime);
    }

    /**
     * @summary 回写审核结果
     *  *
     * @param UpdatePublishAuditResultRequest $request UpdatePublishAuditResultRequest
     * @param UpdatePublishAuditResultHeaders $headers UpdatePublishAuditResultHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdatePublishAuditResultResponse UpdatePublishAuditResultResponse
     */
    public function updatePublishAuditResultWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->agentId)) {
            $body['agentId'] = $request->agentId;
        }
        if (!Utils::isUnset($request->auditId)) {
            $body['auditId'] = $request->auditId;
        }
        if (!Utils::isUnset($request->operatorId)) {
            $body['operatorId'] = $request->operatorId;
        }
        if (!Utils::isUnset($request->rejectReason)) {
            $body['rejectReason'] = $request->rejectReason;
        }
        if (!Utils::isUnset($request->status)) {
            $body['status'] = $request->status;
        }
        if (!Utils::isUnset($request->versionId)) {
            $body['versionId'] = $request->versionId;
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
            'action' => 'UpdatePublishAuditResult',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/enterprisePublishAudit/submitResult',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdatePublishAuditResultResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 回写审核结果
     *  *
     * @param UpdatePublishAuditResultRequest $request UpdatePublishAuditResultRequest
     *
     * @return UpdatePublishAuditResultResponse UpdatePublishAuditResultResponse
     */
    public function updatePublishAuditResult($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdatePublishAuditResultHeaders([]);

        return $this->updatePublishAuditResultWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新机器人配置
     *  *
     * @param UpdateRobotRequest $request UpdateRobotRequest
     * @param UpdateRobotHeaders $headers UpdateRobotHeaders
     * @param RuntimeOptions     $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateRobotResponse UpdateRobotResponse
     */
    public function updateRobotWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->brief)) {
            $body['brief'] = $request->brief;
        }
        if (!Utils::isUnset($request->chatBotEventUrl)) {
            $body['chatBotEventUrl'] = $request->chatBotEventUrl;
        }
        if (!Utils::isUnset($request->description)) {
            $body['description'] = $request->description;
        }
        if (!Utils::isUnset($request->iconMediaId)) {
            $body['iconMediaId'] = $request->iconMediaId;
        }
        if (!Utils::isUnset($request->mode)) {
            $body['mode'] = $request->mode;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->outgoingUrl)) {
            $body['outgoingUrl'] = $request->outgoingUrl;
        }
        if (!Utils::isUnset($request->previewMediaId)) {
            $body['previewMediaId'] = $request->previewMediaId;
        }
        if (!Utils::isUnset($request->unifiedAppId)) {
            $body['unifiedAppId'] = $request->unifiedAppId;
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
            'action' => 'UpdateRobot',
            'version' => 'microApp_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/microApp/robot/update',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateRobotResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新机器人配置
     *  *
     * @param UpdateRobotRequest $request UpdateRobotRequest
     *
     * @return UpdateRobotResponse UpdateRobotResponse
     */
    public function updateRobot($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateRobotHeaders([]);

        return $this->updateRobotWithOptions($request, $headers, $runtime);
    }
}
