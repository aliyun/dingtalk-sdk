<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vyida_2_0;

use AlibabaCloud\OpenApiUtil\OpenApiUtilClient;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\BatchAddOrUpdateRoleMembersHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\BatchAddOrUpdateRoleMembersRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\BatchAddOrUpdateRoleMembersResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\BatchDeleteRoleMembersHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\BatchDeleteRoleMembersRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\BatchDeleteRoleMembersResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\CancelAgentTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\CancelAgentTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\CancelAgentTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\CreateAgentTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\CreateAgentTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\CreateAgentTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\CreateOrUpdateFormDataHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\CreateOrUpdateFormDataRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\CreateOrUpdateFormDataResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\DeleteMatrixDataByRowIdsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\DeleteMatrixDataByRowIdsRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\DeleteMatrixDataByRowIdsResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\FileUploadCallbackHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\FileUploadCallbackRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\FileUploadCallbackResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetAgentTasksHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetAgentTasksRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetAgentTasksResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetFormComponentAliasListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetFormComponentAliasListRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetFormComponentAliasListResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetFormDataByIDHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetFormDataByIDRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetFormDataByIDResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetInstanceByIdHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetInstanceByIdRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetInstanceByIdResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetInstanceIdListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetInstanceIdListRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetInstanceIdListResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetInstancesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetInstancesRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetInstancesResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetMatrixDetailByIdHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetMatrixDetailByIdRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetMatrixDetailByIdResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetRoleDetailByIdHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetRoleDetailByIdRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetRoleDetailByIdResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetUploadCredentialHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetUploadCredentialRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetUploadCredentialResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\RestartInstanceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\RestartInstanceRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\RestartInstanceResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\SaveAndUpdateMatrixDataHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\SaveAndUpdateMatrixDataRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\SaveAndUpdateMatrixDataResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\SaveFormDataHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\SaveFormDataRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\SaveFormDataResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\SearchFormDataIdListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\SearchFormDataIdListRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\SearchFormDataIdListResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\SearchFormDataSecondGenerationHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\SearchFormDataSecondGenerationRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\SearchFormDataSecondGenerationResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\SearchFormDatasHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\SearchFormDatasRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\SearchFormDatasResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\StartInstanceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\StartInstanceRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\StartInstanceResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\UpdateAgentTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\UpdateAgentTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\UpdateAgentTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\UpdateFormDataHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\UpdateFormDataRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\UpdateFormDataResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\UpdateSubTableByRowIdHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\UpdateSubTableByRowIdRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\UpdateSubTableByRowIdResponse;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\UpdateSubTableHeaders;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\UpdateSubTableRequest;
use AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\UpdateSubTableResponse;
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
     * @summary 批量新增/更新角色成员
     *  *
     * @param BatchAddOrUpdateRoleMembersRequest $request BatchAddOrUpdateRoleMembersRequest
     * @param BatchAddOrUpdateRoleMembersHeaders $headers BatchAddOrUpdateRoleMembersHeaders
     * @param RuntimeOptions                     $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchAddOrUpdateRoleMembersResponse BatchAddOrUpdateRoleMembersResponse
     */
    public function batchAddOrUpdateRoleMembersWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->corpId)) {
            $body['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->env)) {
            $body['env'] = $request->env;
        }
        if (!Utils::isUnset($request->membersInfo)) {
            $body['membersInfo'] = $request->membersInfo;
        }
        if (!Utils::isUnset($request->pageNumber)) {
            $body['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $body['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->roleUuid)) {
            $body['roleUuid'] = $request->roleUuid;
        }
        if (!Utils::isUnset($request->token)) {
            $body['token'] = $request->token;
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
            'action' => 'BatchAddOrUpdateRoleMembers',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/resources/roles/upsert',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchAddOrUpdateRoleMembersResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量新增/更新角色成员
     *  *
     * @param BatchAddOrUpdateRoleMembersRequest $request BatchAddOrUpdateRoleMembersRequest
     *
     * @return BatchAddOrUpdateRoleMembersResponse BatchAddOrUpdateRoleMembersResponse
     */
    public function batchAddOrUpdateRoleMembers($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchAddOrUpdateRoleMembersHeaders([]);

        return $this->batchAddOrUpdateRoleMembersWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量删除角色成员
     *  *
     * @param BatchDeleteRoleMembersRequest $request BatchDeleteRoleMembersRequest
     * @param BatchDeleteRoleMembersHeaders $headers BatchDeleteRoleMembersHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchDeleteRoleMembersResponse BatchDeleteRoleMembersResponse
     */
    public function batchDeleteRoleMembersWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->corpId)) {
            $body['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->env)) {
            $body['env'] = $request->env;
        }
        if (!Utils::isUnset($request->memberIds)) {
            $body['memberIds'] = $request->memberIds;
        }
        if (!Utils::isUnset($request->pageNumber)) {
            $body['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $body['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->roleUuid)) {
            $body['roleUuid'] = $request->roleUuid;
        }
        if (!Utils::isUnset($request->token)) {
            $body['token'] = $request->token;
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
            'action' => 'BatchDeleteRoleMembers',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/resources/roles/remove',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchDeleteRoleMembersResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量删除角色成员
     *  *
     * @param BatchDeleteRoleMembersRequest $request BatchDeleteRoleMembersRequest
     *
     * @return BatchDeleteRoleMembersResponse BatchDeleteRoleMembersResponse
     */
    public function batchDeleteRoleMembers($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchDeleteRoleMembersHeaders([]);

        return $this->batchDeleteRoleMembersWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 撤销代理关系
     *  *
     * @param CancelAgentTaskRequest $request CancelAgentTaskRequest
     * @param CancelAgentTaskHeaders $headers CancelAgentTaskHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return CancelAgentTaskResponse CancelAgentTaskResponse
     */
    public function cancelAgentTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->agentType)) {
            $query['agentType'] = $request->agentType;
        }
        if (!Utils::isUnset($request->agentUuid)) {
            $query['agentUuid'] = $request->agentUuid;
        }
        if (!Utils::isUnset($request->corpId)) {
            $query['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->token)) {
            $query['token'] = $request->token;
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
            'action' => 'CancelAgentTask',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/resources/agents/cancel',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CancelAgentTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 撤销代理关系
     *  *
     * @param CancelAgentTaskRequest $request CancelAgentTaskRequest
     *
     * @return CancelAgentTaskResponse CancelAgentTaskResponse
     */
    public function cancelAgentTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CancelAgentTaskHeaders([]);

        return $this->cancelAgentTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建代理关系
     *  *
     * @param CreateAgentTaskRequest $request CreateAgentTaskRequest
     * @param CreateAgentTaskHeaders $headers CreateAgentTaskHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateAgentTaskResponse CreateAgentTaskResponse
     */
    public function createAgentTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->agentCategory)) {
            $query['agentCategory'] = $request->agentCategory;
        }
        if (!Utils::isUnset($request->agentRangeType)) {
            $query['agentRangeType'] = $request->agentRangeType;
        }
        if (!Utils::isUnset($request->agentRangeValue)) {
            $query['agentRangeValue'] = $request->agentRangeValue;
        }
        if (!Utils::isUnset($request->agentType)) {
            $query['agentType'] = $request->agentType;
        }
        if (!Utils::isUnset($request->agentUserId)) {
            $query['agentUserId'] = $request->agentUserId;
        }
        if (!Utils::isUnset($request->corpId)) {
            $query['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->endTimestamp)) {
            $query['endTimestamp'] = $request->endTimestamp;
        }
        if (!Utils::isUnset($request->needNoticePrincipal)) {
            $query['needNoticePrincipal'] = $request->needNoticePrincipal;
        }
        if (!Utils::isUnset($request->principalUserId)) {
            $query['principalUserId'] = $request->principalUserId;
        }
        if (!Utils::isUnset($request->startTimestamp)) {
            $query['startTimestamp'] = $request->startTimestamp;
        }
        if (!Utils::isUnset($request->token)) {
            $query['token'] = $request->token;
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
            'action' => 'CreateAgentTask',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/resources/agents/insert',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateAgentTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建代理关系
     *  *
     * @param CreateAgentTaskRequest $request CreateAgentTaskRequest
     *
     * @return CreateAgentTaskResponse CreateAgentTaskResponse
     */
    public function createAgentTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateAgentTaskHeaders([]);

        return $this->createAgentTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 新增或更新表单实例
     *  *
     * @param CreateOrUpdateFormDataRequest $request CreateOrUpdateFormDataRequest
     * @param CreateOrUpdateFormDataHeaders $headers CreateOrUpdateFormDataHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateOrUpdateFormDataResponse CreateOrUpdateFormDataResponse
     */
    public function createOrUpdateFormDataWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->appType)) {
            $body['appType'] = $request->appType;
        }
        if (!Utils::isUnset($request->env)) {
            $body['env'] = $request->env;
        }
        if (!Utils::isUnset($request->formDataJson)) {
            $body['formDataJson'] = $request->formDataJson;
        }
        if (!Utils::isUnset($request->formUuid)) {
            $body['formUuid'] = $request->formUuid;
        }
        if (!Utils::isUnset($request->noExecuteExpression)) {
            $body['noExecuteExpression'] = $request->noExecuteExpression;
        }
        if (!Utils::isUnset($request->searchCondition)) {
            $body['searchCondition'] = $request->searchCondition;
        }
        if (!Utils::isUnset($request->systemToken)) {
            $body['systemToken'] = $request->systemToken;
        }
        if (!Utils::isUnset($request->useAlias)) {
            $body['useAlias'] = $request->useAlias;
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
            'action' => 'CreateOrUpdateFormData',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/instances/insertOrUpdate',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateOrUpdateFormDataResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 新增或更新表单实例
     *  *
     * @param CreateOrUpdateFormDataRequest $request CreateOrUpdateFormDataRequest
     *
     * @return CreateOrUpdateFormDataResponse CreateOrUpdateFormDataResponse
     */
    public function createOrUpdateFormData($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateOrUpdateFormDataHeaders([]);

        return $this->createOrUpdateFormDataWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量删除矩阵明细数据
     *  *
     * @param DeleteMatrixDataByRowIdsRequest $request DeleteMatrixDataByRowIdsRequest
     * @param DeleteMatrixDataByRowIdsHeaders $headers DeleteMatrixDataByRowIdsHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return DeleteMatrixDataByRowIdsResponse DeleteMatrixDataByRowIdsResponse
     */
    public function deleteMatrixDataByRowIdsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->corpId)) {
            $body['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->env)) {
            $body['env'] = $request->env;
        }
        if (!Utils::isUnset($request->matrixId)) {
            $body['matrixId'] = $request->matrixId;
        }
        if (!Utils::isUnset($request->rowIds)) {
            $body['rowIds'] = $request->rowIds;
        }
        if (!Utils::isUnset($request->token)) {
            $body['token'] = $request->token;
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
            'action' => 'DeleteMatrixDataByRowIds',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/resources/matrices/remove',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DeleteMatrixDataByRowIdsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量删除矩阵明细数据
     *  *
     * @param DeleteMatrixDataByRowIdsRequest $request DeleteMatrixDataByRowIdsRequest
     *
     * @return DeleteMatrixDataByRowIdsResponse DeleteMatrixDataByRowIdsResponse
     */
    public function deleteMatrixDataByRowIds($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteMatrixDataByRowIdsHeaders([]);

        return $this->deleteMatrixDataByRowIdsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 附件上传callback
     *  *
     * @param string                    $appType
     * @param FileUploadCallbackRequest $request FileUploadCallbackRequest
     * @param FileUploadCallbackHeaders $headers FileUploadCallbackHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return FileUploadCallbackResponse FileUploadCallbackResponse
     */
    public function fileUploadCallbackWithOptions($appType, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->businessType)) {
            $query['businessType'] = $request->businessType;
        }
        if (!Utils::isUnset($request->fileName)) {
            $query['fileName'] = $request->fileName;
        }
        if (!Utils::isUnset($request->fileSize)) {
            $query['fileSize'] = $request->fileSize;
        }
        if (!Utils::isUnset($request->fileSource)) {
            $query['fileSource'] = $request->fileSource;
        }
        if (!Utils::isUnset($request->formUuid)) {
            $query['formUuid'] = $request->formUuid;
        }
        if (!Utils::isUnset($request->language)) {
            $query['language'] = $request->language;
        }
        if (!Utils::isUnset($request->objectName)) {
            $query['objectName'] = $request->objectName;
        }
        if (!Utils::isUnset($request->procInstId)) {
            $query['procInstId'] = $request->procInstId;
        }
        if (!Utils::isUnset($request->systemToken)) {
            $query['systemToken'] = $request->systemToken;
        }
        if (!Utils::isUnset($request->uploadToken)) {
            $query['uploadToken'] = $request->uploadToken;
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
            'action' => 'FileUploadCallback',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/app/' . $appType . '/file/uploadCallback',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return FileUploadCallbackResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 附件上传callback
     *  *
     * @param string                    $appType
     * @param FileUploadCallbackRequest $request FileUploadCallbackRequest
     *
     * @return FileUploadCallbackResponse FileUploadCallbackResponse
     */
    public function fileUploadCallback($appType, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new FileUploadCallbackHeaders([]);

        return $this->fileUploadCallbackWithOptions($appType, $request, $headers, $runtime);
    }

    /**
     * @summary 获取代理列表
     *  *
     * @param GetAgentTasksRequest $request GetAgentTasksRequest
     * @param GetAgentTasksHeaders $headers GetAgentTasksHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return GetAgentTasksResponse GetAgentTasksResponse
     */
    public function getAgentTasksWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->agentUuid)) {
            $query['agentUuid'] = $request->agentUuid;
        }
        if (!Utils::isUnset($request->corpId)) {
            $query['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->keywords)) {
            $query['keywords'] = $request->keywords;
        }
        if (!Utils::isUnset($request->pageNumber)) {
            $query['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->status)) {
            $query['status'] = $request->status;
        }
        if (!Utils::isUnset($request->token)) {
            $query['token'] = $request->token;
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
            'action' => 'GetAgentTasks',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/resources/agents',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetAgentTasksResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取代理列表
     *  *
     * @param GetAgentTasksRequest $request GetAgentTasksRequest
     *
     * @return GetAgentTasksResponse GetAgentTasksResponse
     */
    public function getAgentTasks($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetAgentTasksHeaders([]);

        return $this->getAgentTasksWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取表单组件别名列表
     *  *
     * @param string                           $appType
     * @param string                           $formUuid
     * @param GetFormComponentAliasListRequest $request  GetFormComponentAliasListRequest
     * @param GetFormComponentAliasListHeaders $headers  GetFormComponentAliasListHeaders
     * @param RuntimeOptions                   $runtime  runtime options for this request RuntimeOptions
     *
     * @return GetFormComponentAliasListResponse GetFormComponentAliasListResponse
     */
    public function getFormComponentAliasListWithOptions($appType, $formUuid, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->language)) {
            $query['language'] = $request->language;
        }
        if (!Utils::isUnset($request->systemToken)) {
            $query['systemToken'] = $request->systemToken;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        if (!Utils::isUnset($request->version)) {
            $query['version'] = $request->version;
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
            'action' => 'GetFormComponentAliasList',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/component/alias/' . $appType . '/' . $formUuid . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetFormComponentAliasListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取表单组件别名列表
     *  *
     * @param string                           $appType
     * @param string                           $formUuid
     * @param GetFormComponentAliasListRequest $request  GetFormComponentAliasListRequest
     *
     * @return GetFormComponentAliasListResponse GetFormComponentAliasListResponse
     */
    public function getFormComponentAliasList($appType, $formUuid, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetFormComponentAliasListHeaders([]);

        return $this->getFormComponentAliasListWithOptions($appType, $formUuid, $request, $headers, $runtime);
    }

    /**
     * @summary 根据表单 ID 查询实例详情
     *  *
     * @param string                 $id
     * @param GetFormDataByIDRequest $request GetFormDataByIDRequest
     * @param GetFormDataByIDHeaders $headers GetFormDataByIDHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return GetFormDataByIDResponse GetFormDataByIDResponse
     */
    public function getFormDataByIDWithOptions($id, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->appType)) {
            $query['appType'] = $request->appType;
        }
        if (!Utils::isUnset($request->env)) {
            $query['env'] = $request->env;
        }
        if (!Utils::isUnset($request->formUuid)) {
            $query['formUuid'] = $request->formUuid;
        }
        if (!Utils::isUnset($request->language)) {
            $query['language'] = $request->language;
        }
        if (!Utils::isUnset($request->systemToken)) {
            $query['systemToken'] = $request->systemToken;
        }
        if (!Utils::isUnset($request->useAlias)) {
            $query['useAlias'] = $request->useAlias;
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
            'action' => 'GetFormDataByID',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/instances/' . $id . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetFormDataByIDResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据表单 ID 查询实例详情
     *  *
     * @param string                 $id
     * @param GetFormDataByIDRequest $request GetFormDataByIDRequest
     *
     * @return GetFormDataByIDResponse GetFormDataByIDResponse
     */
    public function getFormDataByID($id, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetFormDataByIDHeaders([]);

        return $this->getFormDataByIDWithOptions($id, $request, $headers, $runtime);
    }

    /**
     * @summary 根据实例 ID 获取流程实例详情
     *  *
     * @param string                 $id
     * @param GetInstanceByIdRequest $request GetInstanceByIdRequest
     * @param GetInstanceByIdHeaders $headers GetInstanceByIdHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return GetInstanceByIdResponse GetInstanceByIdResponse
     */
    public function getInstanceByIdWithOptions($id, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->appType)) {
            $query['appType'] = $request->appType;
        }
        if (!Utils::isUnset($request->env)) {
            $query['env'] = $request->env;
        }
        if (!Utils::isUnset($request->formUuid)) {
            $query['formUuid'] = $request->formUuid;
        }
        if (!Utils::isUnset($request->language)) {
            $query['language'] = $request->language;
        }
        if (!Utils::isUnset($request->systemToken)) {
            $query['systemToken'] = $request->systemToken;
        }
        if (!Utils::isUnset($request->useAlias)) {
            $query['useAlias'] = $request->useAlias;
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
            'action' => 'GetInstanceById',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/processes/instancesInfos/' . $id . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetInstanceByIdResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据实例 ID 获取流程实例详情
     *  *
     * @param string                 $id
     * @param GetInstanceByIdRequest $request GetInstanceByIdRequest
     *
     * @return GetInstanceByIdResponse GetInstanceByIdResponse
     */
    public function getInstanceById($id, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetInstanceByIdHeaders([]);

        return $this->getInstanceByIdWithOptions($id, $request, $headers, $runtime);
    }

    /**
     * @summary 根据条件搜索流程实例 ID
     *  *
     * @param GetInstanceIdListRequest $request GetInstanceIdListRequest
     * @param GetInstanceIdListHeaders $headers GetInstanceIdListHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return GetInstanceIdListResponse GetInstanceIdListResponse
     */
    public function getInstanceIdListWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->pageNumber)) {
            $query['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
        }
        $body = [];
        if (!Utils::isUnset($request->appType)) {
            $body['appType'] = $request->appType;
        }
        if (!Utils::isUnset($request->approvedResult)) {
            $body['approvedResult'] = $request->approvedResult;
        }
        if (!Utils::isUnset($request->createFromTimeGMT)) {
            $body['createFromTimeGMT'] = $request->createFromTimeGMT;
        }
        if (!Utils::isUnset($request->createToTimeGMT)) {
            $body['createToTimeGMT'] = $request->createToTimeGMT;
        }
        if (!Utils::isUnset($request->env)) {
            $body['env'] = $request->env;
        }
        if (!Utils::isUnset($request->formUuid)) {
            $body['formUuid'] = $request->formUuid;
        }
        if (!Utils::isUnset($request->instanceStatus)) {
            $body['instanceStatus'] = $request->instanceStatus;
        }
        if (!Utils::isUnset($request->language)) {
            $body['language'] = $request->language;
        }
        if (!Utils::isUnset($request->modifiedFromTimeGMT)) {
            $body['modifiedFromTimeGMT'] = $request->modifiedFromTimeGMT;
        }
        if (!Utils::isUnset($request->modifiedToTimeGMT)) {
            $body['modifiedToTimeGMT'] = $request->modifiedToTimeGMT;
        }
        if (!Utils::isUnset($request->originatorId)) {
            $body['originatorId'] = $request->originatorId;
        }
        if (!Utils::isUnset($request->searchFieldJson)) {
            $body['searchFieldJson'] = $request->searchFieldJson;
        }
        if (!Utils::isUnset($request->systemToken)) {
            $body['systemToken'] = $request->systemToken;
        }
        if (!Utils::isUnset($request->taskId)) {
            $body['taskId'] = $request->taskId;
        }
        if (!Utils::isUnset($request->useAlias)) {
            $body['useAlias'] = $request->useAlias;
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
            'query' => OpenApiUtilClient::query($query),
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'GetInstanceIdList',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/processes/instanceIds',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetInstanceIdListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据条件搜索流程实例 ID
     *  *
     * @param GetInstanceIdListRequest $request GetInstanceIdListRequest
     *
     * @return GetInstanceIdListResponse GetInstanceIdListResponse
     */
    public function getInstanceIdList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetInstanceIdListHeaders([]);

        return $this->getInstanceIdListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 根据搜索条件获取流程表单实例详情
     *  *
     * @param GetInstancesRequest $request GetInstancesRequest
     * @param GetInstancesHeaders $headers GetInstancesHeaders
     * @param RuntimeOptions      $runtime runtime options for this request RuntimeOptions
     *
     * @return GetInstancesResponse GetInstancesResponse
     */
    public function getInstancesWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->pageNumber)) {
            $query['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
        }
        $body = [];
        if (!Utils::isUnset($request->appType)) {
            $body['appType'] = $request->appType;
        }
        if (!Utils::isUnset($request->approvedResult)) {
            $body['approvedResult'] = $request->approvedResult;
        }
        if (!Utils::isUnset($request->createFromTimeGMT)) {
            $body['createFromTimeGMT'] = $request->createFromTimeGMT;
        }
        if (!Utils::isUnset($request->createToTimeGMT)) {
            $body['createToTimeGMT'] = $request->createToTimeGMT;
        }
        if (!Utils::isUnset($request->formUuid)) {
            $body['formUuid'] = $request->formUuid;
        }
        if (!Utils::isUnset($request->instanceStatus)) {
            $body['instanceStatus'] = $request->instanceStatus;
        }
        if (!Utils::isUnset($request->language)) {
            $body['language'] = $request->language;
        }
        if (!Utils::isUnset($request->modifiedFromTimeGMT)) {
            $body['modifiedFromTimeGMT'] = $request->modifiedFromTimeGMT;
        }
        if (!Utils::isUnset($request->modifiedToTimeGMT)) {
            $body['modifiedToTimeGMT'] = $request->modifiedToTimeGMT;
        }
        if (!Utils::isUnset($request->orderConfigJson)) {
            $body['orderConfigJson'] = $request->orderConfigJson;
        }
        if (!Utils::isUnset($request->originatorId)) {
            $body['originatorId'] = $request->originatorId;
        }
        if (!Utils::isUnset($request->searchFieldJson)) {
            $body['searchFieldJson'] = $request->searchFieldJson;
        }
        if (!Utils::isUnset($request->systemToken)) {
            $body['systemToken'] = $request->systemToken;
        }
        if (!Utils::isUnset($request->taskId)) {
            $body['taskId'] = $request->taskId;
        }
        if (!Utils::isUnset($request->useAlias)) {
            $body['useAlias'] = $request->useAlias;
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
            'query' => OpenApiUtilClient::query($query),
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'GetInstances',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/processes/instances',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetInstancesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据搜索条件获取流程表单实例详情
     *  *
     * @param GetInstancesRequest $request GetInstancesRequest
     *
     * @return GetInstancesResponse GetInstancesResponse
     */
    public function getInstances($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetInstancesHeaders([]);

        return $this->getInstancesWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取权限矩阵数据详情
     *  *
     * @param GetMatrixDetailByIdRequest $request GetMatrixDetailByIdRequest
     * @param GetMatrixDetailByIdHeaders $headers GetMatrixDetailByIdHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return GetMatrixDetailByIdResponse GetMatrixDetailByIdResponse
     */
    public function getMatrixDetailByIdWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->corpId)) {
            $query['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->env)) {
            $query['env'] = $request->env;
        }
        if (!Utils::isUnset($request->matrixId)) {
            $query['matrixId'] = $request->matrixId;
        }
        if (!Utils::isUnset($request->pageNumber)) {
            $query['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->token)) {
            $query['token'] = $request->token;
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
            'action' => 'GetMatrixDetailById',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/resources/matrices',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetMatrixDetailByIdResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取权限矩阵数据详情
     *  *
     * @param GetMatrixDetailByIdRequest $request GetMatrixDetailByIdRequest
     *
     * @return GetMatrixDetailByIdResponse GetMatrixDetailByIdResponse
     */
    public function getMatrixDetailById($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetMatrixDetailByIdHeaders([]);

        return $this->getMatrixDetailByIdWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取角色详情和成员列表
     *  *
     * @param GetRoleDetailByIdRequest $request GetRoleDetailByIdRequest
     * @param GetRoleDetailByIdHeaders $headers GetRoleDetailByIdHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return GetRoleDetailByIdResponse GetRoleDetailByIdResponse
     */
    public function getRoleDetailByIdWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->corpId)) {
            $query['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->env)) {
            $query['env'] = $request->env;
        }
        if (!Utils::isUnset($request->pageNumber)) {
            $query['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->roleUuid)) {
            $query['roleUuid'] = $request->roleUuid;
        }
        if (!Utils::isUnset($request->token)) {
            $query['token'] = $request->token;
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
            'action' => 'GetRoleDetailById',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/resources/roles',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetRoleDetailByIdResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取角色详情和成员列表
     *  *
     * @param GetRoleDetailByIdRequest $request GetRoleDetailByIdRequest
     *
     * @return GetRoleDetailByIdResponse GetRoleDetailByIdResponse
     */
    public function getRoleDetailById($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetRoleDetailByIdHeaders([]);

        return $this->getRoleDetailByIdWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取文件上传的授权链接
     *  *
     * @param string                     $appType
     * @param GetUploadCredentialRequest $request GetUploadCredentialRequest
     * @param GetUploadCredentialHeaders $headers GetUploadCredentialHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return GetUploadCredentialResponse GetUploadCredentialResponse
     */
    public function getUploadCredentialWithOptions($appType, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->contentType)) {
            $query['contentType'] = $request->contentType;
        }
        if (!Utils::isUnset($request->fileName)) {
            $query['fileName'] = $request->fileName;
        }
        if (!Utils::isUnset($request->fileSize)) {
            $query['fileSize'] = $request->fileSize;
        }
        if (!Utils::isUnset($request->formUuid)) {
            $query['formUuid'] = $request->formUuid;
        }
        if (!Utils::isUnset($request->procInstId)) {
            $query['procInstId'] = $request->procInstId;
        }
        if (!Utils::isUnset($request->systemToken)) {
            $query['systemToken'] = $request->systemToken;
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
            'action' => 'GetUploadCredential',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/app/' . $appType . '/file/credential',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetUploadCredentialResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取文件上传的授权链接
     *  *
     * @param string                     $appType
     * @param GetUploadCredentialRequest $request GetUploadCredentialRequest
     *
     * @return GetUploadCredentialResponse GetUploadCredentialResponse
     */
    public function getUploadCredential($appType, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetUploadCredentialHeaders([]);

        return $this->getUploadCredentialWithOptions($appType, $request, $headers, $runtime);
    }

    /**
     * @summary 退回流程实例
     *  *
     * @param RestartInstanceRequest $request RestartInstanceRequest
     * @param RestartInstanceHeaders $headers RestartInstanceHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return RestartInstanceResponse RestartInstanceResponse
     */
    public function restartInstanceWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->appType)) {
            $body['appType'] = $request->appType;
        }
        if (!Utils::isUnset($request->currentActivityId)) {
            $body['currentActivityId'] = $request->currentActivityId;
        }
        if (!Utils::isUnset($request->envProfile)) {
            $body['envProfile'] = $request->envProfile;
        }
        if (!Utils::isUnset($request->formUuid)) {
            $body['formUuid'] = $request->formUuid;
        }
        if (!Utils::isUnset($request->procInstanceId)) {
            $body['procInstanceId'] = $request->procInstanceId;
        }
        if (!Utils::isUnset($request->remark)) {
            $body['remark'] = $request->remark;
        }
        if (!Utils::isUnset($request->systemToken)) {
            $body['systemToken'] = $request->systemToken;
        }
        if (!Utils::isUnset($request->targetActivityId)) {
            $body['targetActivityId'] = $request->targetActivityId;
        }
        if (!Utils::isUnset($request->taskId)) {
            $body['taskId'] = $request->taskId;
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
            'action' => 'RestartInstance',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/processes/instances/restartInstance',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'none',
        ]);

        return RestartInstanceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 退回流程实例
     *  *
     * @param RestartInstanceRequest $request RestartInstanceRequest
     *
     * @return RestartInstanceResponse RestartInstanceResponse
     */
    public function restartInstance($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new RestartInstanceHeaders([]);

        return $this->restartInstanceWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 修改/新增矩阵明细数据
     *  *
     * @param SaveAndUpdateMatrixDataRequest $request SaveAndUpdateMatrixDataRequest
     * @param SaveAndUpdateMatrixDataHeaders $headers SaveAndUpdateMatrixDataHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return SaveAndUpdateMatrixDataResponse SaveAndUpdateMatrixDataResponse
     */
    public function saveAndUpdateMatrixDataWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->corpId)) {
            $body['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->dataJson)) {
            $body['dataJson'] = $request->dataJson;
        }
        if (!Utils::isUnset($request->env)) {
            $body['env'] = $request->env;
        }
        if (!Utils::isUnset($request->matrixId)) {
            $body['matrixId'] = $request->matrixId;
        }
        if (!Utils::isUnset($request->token)) {
            $body['token'] = $request->token;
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
            'action' => 'SaveAndUpdateMatrixData',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/resources/matrices/upsert',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SaveAndUpdateMatrixDataResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 修改/新增矩阵明细数据
     *  *
     * @param SaveAndUpdateMatrixDataRequest $request SaveAndUpdateMatrixDataRequest
     *
     * @return SaveAndUpdateMatrixDataResponse SaveAndUpdateMatrixDataResponse
     */
    public function saveAndUpdateMatrixData($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SaveAndUpdateMatrixDataHeaders([]);

        return $this->saveAndUpdateMatrixDataWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 新增表单实例
     *  *
     * @param SaveFormDataRequest $request SaveFormDataRequest
     * @param SaveFormDataHeaders $headers SaveFormDataHeaders
     * @param RuntimeOptions      $runtime runtime options for this request RuntimeOptions
     *
     * @return SaveFormDataResponse SaveFormDataResponse
     */
    public function saveFormDataWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->appType)) {
            $body['appType'] = $request->appType;
        }
        if (!Utils::isUnset($request->env)) {
            $body['env'] = $request->env;
        }
        if (!Utils::isUnset($request->formDataJson)) {
            $body['formDataJson'] = $request->formDataJson;
        }
        if (!Utils::isUnset($request->formUuid)) {
            $body['formUuid'] = $request->formUuid;
        }
        if (!Utils::isUnset($request->language)) {
            $body['language'] = $request->language;
        }
        if (!Utils::isUnset($request->systemToken)) {
            $body['systemToken'] = $request->systemToken;
        }
        if (!Utils::isUnset($request->useAlias)) {
            $body['useAlias'] = $request->useAlias;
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
            'action' => 'SaveFormData',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/instances',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SaveFormDataResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 新增表单实例
     *  *
     * @param SaveFormDataRequest $request SaveFormDataRequest
     *
     * @return SaveFormDataResponse SaveFormDataResponse
     */
    public function saveFormData($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SaveFormDataHeaders([]);

        return $this->saveFormDataWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 根据条件搜索表单实例 ID 列表
     *  *
     * @param string                      $appType
     * @param string                      $formUuid
     * @param SearchFormDataIdListRequest $request  SearchFormDataIdListRequest
     * @param SearchFormDataIdListHeaders $headers  SearchFormDataIdListHeaders
     * @param RuntimeOptions              $runtime  runtime options for this request RuntimeOptions
     *
     * @return SearchFormDataIdListResponse SearchFormDataIdListResponse
     */
    public function searchFormDataIdListWithOptions($appType, $formUuid, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->pageNumber)) {
            $query['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
        }
        $body = [];
        if (!Utils::isUnset($request->createFromTimeGMT)) {
            $body['createFromTimeGMT'] = $request->createFromTimeGMT;
        }
        if (!Utils::isUnset($request->createToTimeGMT)) {
            $body['createToTimeGMT'] = $request->createToTimeGMT;
        }
        if (!Utils::isUnset($request->language)) {
            $body['language'] = $request->language;
        }
        if (!Utils::isUnset($request->modifiedFromTimeGMT)) {
            $body['modifiedFromTimeGMT'] = $request->modifiedFromTimeGMT;
        }
        if (!Utils::isUnset($request->modifiedToTimeGMT)) {
            $body['modifiedToTimeGMT'] = $request->modifiedToTimeGMT;
        }
        if (!Utils::isUnset($request->originatorId)) {
            $body['originatorId'] = $request->originatorId;
        }
        if (!Utils::isUnset($request->searchFieldJson)) {
            $body['searchFieldJson'] = $request->searchFieldJson;
        }
        if (!Utils::isUnset($request->systemToken)) {
            $body['systemToken'] = $request->systemToken;
        }
        if (!Utils::isUnset($request->useAlias)) {
            $body['useAlias'] = $request->useAlias;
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
            'query' => OpenApiUtilClient::query($query),
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'SearchFormDataIdList',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/instances/ids/' . $appType . '/' . $formUuid . '',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SearchFormDataIdListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据条件搜索表单实例 ID 列表
     *  *
     * @param string                      $appType
     * @param string                      $formUuid
     * @param SearchFormDataIdListRequest $request  SearchFormDataIdListRequest
     *
     * @return SearchFormDataIdListResponse SearchFormDataIdListResponse
     */
    public function searchFormDataIdList($appType, $formUuid, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SearchFormDataIdListHeaders([]);

        return $this->searchFormDataIdListWithOptions($appType, $formUuid, $request, $headers, $runtime);
    }

    /**
     * @summary 通过高级检索条件查询表单实例
     *  *
     * @param SearchFormDataSecondGenerationRequest $request SearchFormDataSecondGenerationRequest
     * @param SearchFormDataSecondGenerationHeaders $headers SearchFormDataSecondGenerationHeaders
     * @param RuntimeOptions                        $runtime runtime options for this request RuntimeOptions
     *
     * @return SearchFormDataSecondGenerationResponse SearchFormDataSecondGenerationResponse
     */
    public function searchFormDataSecondGenerationWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->appType)) {
            $body['appType'] = $request->appType;
        }
        if (!Utils::isUnset($request->createFromTimeGMT)) {
            $body['createFromTimeGMT'] = $request->createFromTimeGMT;
        }
        if (!Utils::isUnset($request->createToTimeGMT)) {
            $body['createToTimeGMT'] = $request->createToTimeGMT;
        }
        if (!Utils::isUnset($request->env)) {
            $body['env'] = $request->env;
        }
        if (!Utils::isUnset($request->formUuid)) {
            $body['formUuid'] = $request->formUuid;
        }
        if (!Utils::isUnset($request->modifiedFromTimeGMT)) {
            $body['modifiedFromTimeGMT'] = $request->modifiedFromTimeGMT;
        }
        if (!Utils::isUnset($request->modifiedToTimeGMT)) {
            $body['modifiedToTimeGMT'] = $request->modifiedToTimeGMT;
        }
        if (!Utils::isUnset($request->orderConfigJson)) {
            $body['orderConfigJson'] = $request->orderConfigJson;
        }
        if (!Utils::isUnset($request->originatorId)) {
            $body['originatorId'] = $request->originatorId;
        }
        if (!Utils::isUnset($request->pageNumber)) {
            $body['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $body['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->searchCondition)) {
            $body['searchCondition'] = $request->searchCondition;
        }
        if (!Utils::isUnset($request->systemToken)) {
            $body['systemToken'] = $request->systemToken;
        }
        if (!Utils::isUnset($request->useAlias)) {
            $body['useAlias'] = $request->useAlias;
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
            'action' => 'SearchFormDataSecondGeneration',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/instances/advances/queryAll',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SearchFormDataSecondGenerationResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 通过高级检索条件查询表单实例
     *  *
     * @param SearchFormDataSecondGenerationRequest $request SearchFormDataSecondGenerationRequest
     *
     * @return SearchFormDataSecondGenerationResponse SearchFormDataSecondGenerationResponse
     */
    public function searchFormDataSecondGeneration($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SearchFormDataSecondGenerationHeaders([]);

        return $this->searchFormDataSecondGenerationWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 根据条件搜索表单实例详情列表
     *  *
     * @param SearchFormDatasRequest $request SearchFormDatasRequest
     * @param SearchFormDatasHeaders $headers SearchFormDatasHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return SearchFormDatasResponse SearchFormDatasResponse
     */
    public function searchFormDatasWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->appType)) {
            $body['appType'] = $request->appType;
        }
        if (!Utils::isUnset($request->createFromTimeGMT)) {
            $body['createFromTimeGMT'] = $request->createFromTimeGMT;
        }
        if (!Utils::isUnset($request->createToTimeGMT)) {
            $body['createToTimeGMT'] = $request->createToTimeGMT;
        }
        if (!Utils::isUnset($request->currentPage)) {
            $body['currentPage'] = $request->currentPage;
        }
        if (!Utils::isUnset($request->dynamicOrder)) {
            $body['dynamicOrder'] = $request->dynamicOrder;
        }
        if (!Utils::isUnset($request->formUuid)) {
            $body['formUuid'] = $request->formUuid;
        }
        if (!Utils::isUnset($request->language)) {
            $body['language'] = $request->language;
        }
        if (!Utils::isUnset($request->modifiedFromTimeGMT)) {
            $body['modifiedFromTimeGMT'] = $request->modifiedFromTimeGMT;
        }
        if (!Utils::isUnset($request->modifiedToTimeGMT)) {
            $body['modifiedToTimeGMT'] = $request->modifiedToTimeGMT;
        }
        if (!Utils::isUnset($request->originatorId)) {
            $body['originatorId'] = $request->originatorId;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $body['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->searchFieldJson)) {
            $body['searchFieldJson'] = $request->searchFieldJson;
        }
        if (!Utils::isUnset($request->systemToken)) {
            $body['systemToken'] = $request->systemToken;
        }
        if (!Utils::isUnset($request->useAlias)) {
            $body['useAlias'] = $request->useAlias;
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
            'action' => 'SearchFormDatas',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/instances/search',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SearchFormDatasResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据条件搜索表单实例详情列表
     *  *
     * @param SearchFormDatasRequest $request SearchFormDatasRequest
     *
     * @return SearchFormDatasResponse SearchFormDatasResponse
     */
    public function searchFormDatas($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SearchFormDatasHeaders([]);

        return $this->searchFormDatasWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 发起新的流程实例
     *  *
     * @param StartInstanceRequest $request StartInstanceRequest
     * @param StartInstanceHeaders $headers StartInstanceHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return StartInstanceResponse StartInstanceResponse
     */
    public function startInstanceWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->appType)) {
            $body['appType'] = $request->appType;
        }
        if (!Utils::isUnset($request->departmentId)) {
            $body['departmentId'] = $request->departmentId;
        }
        if (!Utils::isUnset($request->env)) {
            $body['env'] = $request->env;
        }
        if (!Utils::isUnset($request->formDataJson)) {
            $body['formDataJson'] = $request->formDataJson;
        }
        if (!Utils::isUnset($request->formUuid)) {
            $body['formUuid'] = $request->formUuid;
        }
        if (!Utils::isUnset($request->language)) {
            $body['language'] = $request->language;
        }
        if (!Utils::isUnset($request->processCode)) {
            $body['processCode'] = $request->processCode;
        }
        if (!Utils::isUnset($request->processData)) {
            $body['processData'] = $request->processData;
        }
        if (!Utils::isUnset($request->systemToken)) {
            $body['systemToken'] = $request->systemToken;
        }
        if (!Utils::isUnset($request->useAlias)) {
            $body['useAlias'] = $request->useAlias;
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
            'action' => 'StartInstance',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/processes/instances/start',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return StartInstanceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 发起新的流程实例
     *  *
     * @param StartInstanceRequest $request StartInstanceRequest
     *
     * @return StartInstanceResponse StartInstanceResponse
     */
    public function startInstance($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new StartInstanceHeaders([]);

        return $this->startInstanceWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 修改代理信息
     *  *
     * @param UpdateAgentTaskRequest $request UpdateAgentTaskRequest
     * @param UpdateAgentTaskHeaders $headers UpdateAgentTaskHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateAgentTaskResponse UpdateAgentTaskResponse
     */
    public function updateAgentTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->agentRangeType)) {
            $query['agentRangeType'] = $request->agentRangeType;
        }
        if (!Utils::isUnset($request->agentRangeValue)) {
            $query['agentRangeValue'] = $request->agentRangeValue;
        }
        if (!Utils::isUnset($request->agentUserId)) {
            $query['agentUserId'] = $request->agentUserId;
        }
        if (!Utils::isUnset($request->agentUuid)) {
            $query['agentUuid'] = $request->agentUuid;
        }
        if (!Utils::isUnset($request->corpId)) {
            $query['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->endTimestamp)) {
            $query['endTimestamp'] = $request->endTimestamp;
        }
        if (!Utils::isUnset($request->needNoticePrincipal)) {
            $query['needNoticePrincipal'] = $request->needNoticePrincipal;
        }
        if (!Utils::isUnset($request->startTimestamp)) {
            $query['startTimestamp'] = $request->startTimestamp;
        }
        if (!Utils::isUnset($request->token)) {
            $query['token'] = $request->token;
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
            'action' => 'UpdateAgentTask',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/resources/agents/update',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateAgentTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 修改代理信息
     *  *
     * @param UpdateAgentTaskRequest $request UpdateAgentTaskRequest
     *
     * @return UpdateAgentTaskResponse UpdateAgentTaskResponse
     */
    public function updateAgentTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateAgentTaskHeaders([]);

        return $this->updateAgentTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新表单实例
     *  *
     * @param UpdateFormDataRequest $request UpdateFormDataRequest
     * @param UpdateFormDataHeaders $headers UpdateFormDataHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateFormDataResponse UpdateFormDataResponse
     */
    public function updateFormDataWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->appType)) {
            $body['appType'] = $request->appType;
        }
        if (!Utils::isUnset($request->formInstanceId)) {
            $body['formInstanceId'] = $request->formInstanceId;
        }
        if (!Utils::isUnset($request->formUuid)) {
            $body['formUuid'] = $request->formUuid;
        }
        if (!Utils::isUnset($request->language)) {
            $body['language'] = $request->language;
        }
        if (!Utils::isUnset($request->systemToken)) {
            $body['systemToken'] = $request->systemToken;
        }
        if (!Utils::isUnset($request->updateFormDataJson)) {
            $body['updateFormDataJson'] = $request->updateFormDataJson;
        }
        if (!Utils::isUnset($request->useAlias)) {
            $body['useAlias'] = $request->useAlias;
        }
        if (!Utils::isUnset($request->useLatestVersion)) {
            $body['useLatestVersion'] = $request->useLatestVersion;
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
            'action' => 'UpdateFormData',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/instances',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'none',
        ]);

        return UpdateFormDataResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新表单实例
     *  *
     * @param UpdateFormDataRequest $request UpdateFormDataRequest
     *
     * @return UpdateFormDataResponse UpdateFormDataResponse
     */
    public function updateFormData($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateFormDataHeaders([]);

        return $this->updateFormDataWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新宜搭子表单
     *  *
     * @param UpdateSubTableRequest $request UpdateSubTableRequest
     * @param UpdateSubTableHeaders $headers UpdateSubTableHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateSubTableResponse UpdateSubTableResponse
     */
    public function updateSubTableWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->appType)) {
            $body['appType'] = $request->appType;
        }
        if (!Utils::isUnset($request->formInstanceId)) {
            $body['formInstanceId'] = $request->formInstanceId;
        }
        if (!Utils::isUnset($request->language)) {
            $body['language'] = $request->language;
        }
        if (!Utils::isUnset($request->noExecuteExpression)) {
            $body['noExecuteExpression'] = $request->noExecuteExpression;
        }
        if (!Utils::isUnset($request->systemToken)) {
            $body['systemToken'] = $request->systemToken;
        }
        if (!Utils::isUnset($request->tableFieldIds)) {
            $body['tableFieldIds'] = $request->tableFieldIds;
        }
        if (!Utils::isUnset($request->updateFormDataJson)) {
            $body['updateFormDataJson'] = $request->updateFormDataJson;
        }
        if (!Utils::isUnset($request->useAlias)) {
            $body['useAlias'] = $request->useAlias;
        }
        if (!Utils::isUnset($request->useLatestFormSchemaVersion)) {
            $body['useLatestFormSchemaVersion'] = $request->useLatestFormSchemaVersion;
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
            'action' => 'UpdateSubTable',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/updateSubTable',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateSubTableResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新宜搭子表单
     *  *
     * @param UpdateSubTableRequest $request UpdateSubTableRequest
     *
     * @return UpdateSubTableResponse UpdateSubTableResponse
     */
    public function updateSubTable($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateSubTableHeaders([]);

        return $this->updateSubTableWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 通过指定rowId更新宜搭子表单数据
     *  *
     * @param UpdateSubTableByRowIdRequest $request UpdateSubTableByRowIdRequest
     * @param UpdateSubTableByRowIdHeaders $headers UpdateSubTableByRowIdHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateSubTableByRowIdResponse UpdateSubTableByRowIdResponse
     */
    public function updateSubTableByRowIdWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->appType)) {
            $body['appType'] = $request->appType;
        }
        if (!Utils::isUnset($request->formInstanceId)) {
            $body['formInstanceId'] = $request->formInstanceId;
        }
        if (!Utils::isUnset($request->formUuid)) {
            $body['formUuid'] = $request->formUuid;
        }
        if (!Utils::isUnset($request->systemToken)) {
            $body['systemToken'] = $request->systemToken;
        }
        if (!Utils::isUnset($request->tableFieldId)) {
            $body['tableFieldId'] = $request->tableFieldId;
        }
        if (!Utils::isUnset($request->updateSubTableDataJson)) {
            $body['updateSubTableDataJson'] = $request->updateSubTableDataJson;
        }
        if (!Utils::isUnset($request->useAlias)) {
            $body['useAlias'] = $request->useAlias;
        }
        if (!Utils::isUnset($request->useLatestFormSchemaVersion)) {
            $body['useLatestFormSchemaVersion'] = $request->useLatestFormSchemaVersion;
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
            'action' => 'UpdateSubTableByRowId',
            'version' => 'yida_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/yida/forms/updateSubTableByRowId',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateSubTableByRowIdResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 通过指定rowId更新宜搭子表单数据
     *  *
     * @param UpdateSubTableByRowIdRequest $request UpdateSubTableByRowIdRequest
     *
     * @return UpdateSubTableByRowIdResponse UpdateSubTableByRowIdResponse
     */
    public function updateSubTableByRowId($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateSubTableByRowIdHeaders([]);

        return $this->updateSubTableByRowIdWithOptions($request, $headers, $runtime);
    }
}
