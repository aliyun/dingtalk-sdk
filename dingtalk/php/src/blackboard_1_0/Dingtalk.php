<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vblackboard_1_0;

use AlibabaCloud\OpenApiUtil\OpenApiUtilClient;
use AlibabaCloud\SDK\Dingtalk\Vblackboard_1_0\Models\GetBlackboardHeaders;
use AlibabaCloud\SDK\Dingtalk\Vblackboard_1_0\Models\GetBlackboardRequest;
use AlibabaCloud\SDK\Dingtalk\Vblackboard_1_0\Models\GetBlackboardResponse;
use AlibabaCloud\SDK\Dingtalk\Vblackboard_1_0\Models\QueryBlackboardReadUnReadHeaders;
use AlibabaCloud\SDK\Dingtalk\Vblackboard_1_0\Models\QueryBlackboardReadUnReadRequest;
use AlibabaCloud\SDK\Dingtalk\Vblackboard_1_0\Models\QueryBlackboardReadUnReadResponse;
use AlibabaCloud\SDK\Dingtalk\Vblackboard_1_0\Models\QueryBlackboardSpaceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vblackboard_1_0\Models\QueryBlackboardSpaceRequest;
use AlibabaCloud\SDK\Dingtalk\Vblackboard_1_0\Models\QueryBlackboardSpaceResponse;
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
     * @summary 获取公告详情
     *  *
     * @param GetBlackboardRequest $request GetBlackboardRequest
     * @param GetBlackboardHeaders $headers GetBlackboardHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return GetBlackboardResponse GetBlackboardResponse
     */
    public function getBlackboardWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->blackboardId)) {
            $query['blackboardId'] = $request->blackboardId;
        }
        if (!Utils::isUnset($request->operationUserId)) {
            $query['operationUserId'] = $request->operationUserId;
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
            'action' => 'GetBlackboard',
            'version' => 'blackboard_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/blackboard/get_blackboard',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetBlackboardResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取公告详情
     *  *
     * @param GetBlackboardRequest $request GetBlackboardRequest
     *
     * @return GetBlackboardResponse GetBlackboardResponse
     */
    public function getBlackboard($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetBlackboardHeaders([]);

        return $this->getBlackboardWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询公告已读未读人员列表
     *  *
     * @param QueryBlackboardReadUnReadRequest $request QueryBlackboardReadUnReadRequest
     * @param QueryBlackboardReadUnReadHeaders $headers QueryBlackboardReadUnReadHeaders
     * @param RuntimeOptions                   $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryBlackboardReadUnReadResponse QueryBlackboardReadUnReadResponse
     */
    public function queryBlackboardReadUnReadWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->blackboardId)) {
            $query['blackboardId'] = $request->blackboardId;
        }
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->operationUserId)) {
            $query['operationUserId'] = $request->operationUserId;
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
            'action' => 'QueryBlackboardReadUnRead',
            'version' => 'blackboard_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/blackboard/readers',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryBlackboardReadUnReadResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询公告已读未读人员列表
     *  *
     * @param QueryBlackboardReadUnReadRequest $request QueryBlackboardReadUnReadRequest
     *
     * @return QueryBlackboardReadUnReadResponse QueryBlackboardReadUnReadResponse
     */
    public function queryBlackboardReadUnRead($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryBlackboardReadUnReadHeaders([]);

        return $this->queryBlackboardReadUnReadWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取公告钉盘空间信息
     *  *
     * @param QueryBlackboardSpaceRequest $request QueryBlackboardSpaceRequest
     * @param QueryBlackboardSpaceHeaders $headers QueryBlackboardSpaceHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryBlackboardSpaceResponse QueryBlackboardSpaceResponse
     */
    public function queryBlackboardSpaceWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operationUserId)) {
            $query['operationUserId'] = $request->operationUserId;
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
            'action' => 'QueryBlackboardSpace',
            'version' => 'blackboard_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/blackboard/spaces',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryBlackboardSpaceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取公告钉盘空间信息
     *  *
     * @param QueryBlackboardSpaceRequest $request QueryBlackboardSpaceRequest
     *
     * @return QueryBlackboardSpaceResponse QueryBlackboardSpaceResponse
     */
    public function queryBlackboardSpace($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryBlackboardSpaceHeaders([]);

        return $this->queryBlackboardSpaceWithOptions($request, $headers, $runtime);
    }
}
