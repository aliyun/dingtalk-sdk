<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vagoal_1_0;

use AlibabaCloud\OpenApiUtil\OpenApiUtilClient;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalBizDataQueryHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalBizDataQueryRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalBizDataQueryResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalCreateProgressHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalCreateProgressRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalCreateProgressResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalEntityCreateHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalEntityCreateRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalEntityCreateResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalEntityUpdateHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalEntityUpdateRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalEntityUpdateResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalFieldUpdateHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalFieldUpdateRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalFieldUpdateResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalFieldUpdateShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalFiscalYearschemeListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalFiscalYearschemeListRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalFiscalYearschemeListResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalIndicatorBatchQueryHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalIndicatorBatchQueryRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalIndicatorBatchQueryResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalIndicatorBatchQueryShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalIndicatorDataPushHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalIndicatorDataPushRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalIndicatorDataPushResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalObjectiveKeyActionListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalObjectiveKeyActionListRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalObjectiveKeyActionListResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalObjectiveProgressListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalObjectiveProgressListRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalObjectiveProgressListResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalObjectiveRuleListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalObjectiveRuleListRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalObjectiveRuleListResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalObjectiveRulePeriodListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalObjectiveRulePeriodListRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalObjectiveRulePeriodListResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalOrgObjectiveListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalOrgObjectiveListRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalOrgObjectiveListResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalOrgObjectiveQueryHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalOrgObjectiveQueryRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalOrgObjectiveQueryResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalOrgObjectiveRuleListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalOrgObjectiveRuleListRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalOrgObjectiveRuleListResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalOrgPerfDocQueryHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalOrgPerfDocQueryRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalOrgPerfDocQueryResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalOrgPerfPlanQueryHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalOrgPerfPlanQueryRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalOrgPerfPlanQueryResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalPerfTaskCreateHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalPerfTaskCreateRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalPerfTaskCreateResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalPerfTaskUpdateHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalPerfTaskUpdateRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalPerfTaskUpdateResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalPeriodListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalPeriodListRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalPeriodListResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalPeriodListShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalSendMessageHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalSendMessageRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalSendMessageResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalUserAdminListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalUserAdminListRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalUserAdminListResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalUserObjectiveListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalUserObjectiveListRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalUserObjectiveListResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalUserSubAdminListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalUserSubAdminListRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\AgoalUserSubAdminListResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\GetDeptScoreCardIndicatorHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\GetDeptScoreCardIndicatorRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\GetDeptScoreCardIndicatorResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\GetIndicatorDetailHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\GetIndicatorDetailRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\GetIndicatorDetailResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\GetObjectiveDetailHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\GetObjectiveDetailRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\GetObjectiveDetailResponse;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\GetObjectiveRuleDetailHeaders;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\GetObjectiveRuleDetailRequest;
use AlibabaCloud\SDK\Dingtalk\Vagoal_1_0\Models\GetObjectiveRuleDetailResponse;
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
     * @summary 业务数据开放
     *  *
     * @param AgoalBizDataQueryRequest $request AgoalBizDataQueryRequest
     * @param AgoalBizDataQueryHeaders $headers AgoalBizDataQueryHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalBizDataQueryResponse AgoalBizDataQueryResponse
     */
    public function agoalBizDataQueryWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->bizCode)) {
            $query['bizCode'] = $request->bizCode;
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
            'action' => 'AgoalBizDataQuery',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/bizData/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalBizDataQueryResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 业务数据开放
     *  *
     * @param AgoalBizDataQueryRequest $request AgoalBizDataQueryRequest
     *
     * @return AgoalBizDataQueryResponse AgoalBizDataQueryResponse
     */
    public function agoalBizDataQuery($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalBizDataQueryHeaders([]);

        return $this->agoalBizDataQueryWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建目标进展
     *  *
     * @param AgoalCreateProgressRequest $request AgoalCreateProgressRequest
     * @param AgoalCreateProgressHeaders $headers AgoalCreateProgressHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalCreateProgressResponse AgoalCreateProgressResponse
     */
    public function agoalCreateProgressWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->krId)) {
            $body['krId'] = $request->krId;
        }
        if (!Utils::isUnset($request->mergeIntoLatestProgress)) {
            $body['mergeIntoLatestProgress'] = $request->mergeIntoLatestProgress;
        }
        if (!Utils::isUnset($request->objectiveId)) {
            $body['objectiveId'] = $request->objectiveId;
        }
        if (!Utils::isUnset($request->plainText)) {
            $body['plainText'] = $request->plainText;
        }
        if (!Utils::isUnset($request->progress)) {
            $body['progress'] = $request->progress;
        }
        if (!Utils::isUnset($request->progressMergePeriod)) {
            $body['progressMergePeriod'] = $request->progressMergePeriod;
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
            'action' => 'AgoalCreateProgress',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/objectives/progresses',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalCreateProgressResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建目标进展
     *  *
     * @param AgoalCreateProgressRequest $request AgoalCreateProgressRequest
     *
     * @return AgoalCreateProgressResponse AgoalCreateProgressResponse
     */
    public function agoalCreateProgress($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalCreateProgressHeaders([]);

        return $this->agoalCreateProgressWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建业务实体
     *  *
     * @param AgoalEntityCreateRequest $request AgoalEntityCreateRequest
     * @param AgoalEntityCreateHeaders $headers AgoalEntityCreateHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalEntityCreateResponse AgoalEntityCreateResponse
     */
    public function agoalEntityCreateWithOptions($request, $headers, $runtime)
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
            'action' => 'AgoalEntityCreate',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/entities',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalEntityCreateResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建业务实体
     *  *
     * @param AgoalEntityCreateRequest $request AgoalEntityCreateRequest
     *
     * @return AgoalEntityCreateResponse AgoalEntityCreateResponse
     */
    public function agoalEntityCreate($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalEntityCreateHeaders([]);

        return $this->agoalEntityCreateWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新业务实体
     *  *
     * @param AgoalEntityUpdateRequest $request AgoalEntityUpdateRequest
     * @param AgoalEntityUpdateHeaders $headers AgoalEntityUpdateHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalEntityUpdateResponse AgoalEntityUpdateResponse
     */
    public function agoalEntityUpdateWithOptions($request, $headers, $runtime)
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
            'action' => 'AgoalEntityUpdate',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/entities',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalEntityUpdateResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新业务实体
     *  *
     * @param AgoalEntityUpdateRequest $request AgoalEntityUpdateRequest
     *
     * @return AgoalEntityUpdateResponse AgoalEntityUpdateResponse
     */
    public function agoalEntityUpdate($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalEntityUpdateHeaders([]);

        return $this->agoalEntityUpdateWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新 Agoal 字段值
     *  *
     * @param AgoalFieldUpdateRequest $tmpReq  AgoalFieldUpdateRequest
     * @param AgoalFieldUpdateHeaders $headers AgoalFieldUpdateHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalFieldUpdateResponse AgoalFieldUpdateResponse
     */
    public function agoalFieldUpdateWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new AgoalFieldUpdateShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->body)) {
            $request->bodyShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->body, 'body', 'json');
        }
        $query = [];
        if (!Utils::isUnset($request->bodyShrink)) {
            $query['body'] = $request->bodyShrink;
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
            'action' => 'AgoalFieldUpdate',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/fields',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalFieldUpdateResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新 Agoal 字段值
     *  *
     * @param AgoalFieldUpdateRequest $request AgoalFieldUpdateRequest
     *
     * @return AgoalFieldUpdateResponse AgoalFieldUpdateResponse
     */
    public function agoalFieldUpdate($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalFieldUpdateHeaders([]);

        return $this->agoalFieldUpdateWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary agoal财年方案列表
     *  *
     * @param AgoalFiscalYearschemeListRequest $request AgoalFiscalYearschemeListRequest
     * @param AgoalFiscalYearschemeListHeaders $headers AgoalFiscalYearschemeListHeaders
     * @param RuntimeOptions                   $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalFiscalYearschemeListResponse AgoalFiscalYearschemeListResponse
     */
    public function agoalFiscalYearschemeListWithOptions($request, $headers, $runtime)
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
            'action' => 'AgoalFiscalYearschemeList',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/period/scheme/list',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalFiscalYearschemeListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary agoal财年方案列表
     *  *
     * @param AgoalFiscalYearschemeListRequest $request AgoalFiscalYearschemeListRequest
     *
     * @return AgoalFiscalYearschemeListResponse AgoalFiscalYearschemeListResponse
     */
    public function agoalFiscalYearschemeList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalFiscalYearschemeListHeaders([]);

        return $this->agoalFiscalYearschemeListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 通过指标编码批量查询指标列表
     *  *
     * @param AgoalIndicatorBatchQueryRequest $tmpReq  AgoalIndicatorBatchQueryRequest
     * @param AgoalIndicatorBatchQueryHeaders $headers AgoalIndicatorBatchQueryHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalIndicatorBatchQueryResponse AgoalIndicatorBatchQueryResponse
     */
    public function agoalIndicatorBatchQueryWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new AgoalIndicatorBatchQueryShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->codeList)) {
            $request->codeListShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->codeList, 'codeList', 'json');
        }
        $query = [];
        if (!Utils::isUnset($request->codeListShrink)) {
            $query['codeList'] = $request->codeListShrink;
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
            'action' => 'AgoalIndicatorBatchQuery',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/indicator/batch/query',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalIndicatorBatchQueryResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 通过指标编码批量查询指标列表
     *  *
     * @param AgoalIndicatorBatchQueryRequest $request AgoalIndicatorBatchQueryRequest
     *
     * @return AgoalIndicatorBatchQueryResponse AgoalIndicatorBatchQueryResponse
     */
    public function agoalIndicatorBatchQuery($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalIndicatorBatchQueryHeaders([]);

        return $this->agoalIndicatorBatchQueryWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 通过指标编码推送指标时间维度数据
     *  *
     * @param AgoalIndicatorDataPushRequest $request AgoalIndicatorDataPushRequest
     * @param AgoalIndicatorDataPushHeaders $headers AgoalIndicatorDataPushHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalIndicatorDataPushResponse AgoalIndicatorDataPushResponse
     */
    public function agoalIndicatorDataPushWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->code)) {
            $body['code'] = $request->code;
        }
        if (!Utils::isUnset($request->data)) {
            $body['data'] = $request->data;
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
            'action' => 'AgoalIndicatorDataPush',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/indicator/data/push',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalIndicatorDataPushResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 通过指标编码推送指标时间维度数据
     *  *
     * @param AgoalIndicatorDataPushRequest $request AgoalIndicatorDataPushRequest
     *
     * @return AgoalIndicatorDataPushResponse AgoalIndicatorDataPushResponse
     */
    public function agoalIndicatorDataPush($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalIndicatorDataPushHeaders([]);

        return $this->agoalIndicatorDataPushWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取Agoal指定目标或者关键结果关联的关键行动
     *  *
     * @param AgoalObjectiveKeyActionListRequest $request AgoalObjectiveKeyActionListRequest
     * @param AgoalObjectiveKeyActionListHeaders $headers AgoalObjectiveKeyActionListHeaders
     * @param RuntimeOptions                     $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalObjectiveKeyActionListResponse AgoalObjectiveKeyActionListResponse
     */
    public function agoalObjectiveKeyActionListWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->dingUserId)) {
            $query['dingUserId'] = $request->dingUserId;
        }
        if (!Utils::isUnset($request->keyResultId)) {
            $query['keyResultId'] = $request->keyResultId;
        }
        if (!Utils::isUnset($request->objectiveId)) {
            $query['objectiveId'] = $request->objectiveId;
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
            'action' => 'AgoalObjectiveKeyActionList',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/objectives/keyActionLists',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalObjectiveKeyActionListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取Agoal指定目标或者关键结果关联的关键行动
     *  *
     * @param AgoalObjectiveKeyActionListRequest $request AgoalObjectiveKeyActionListRequest
     *
     * @return AgoalObjectiveKeyActionListResponse AgoalObjectiveKeyActionListResponse
     */
    public function agoalObjectiveKeyActionList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalObjectiveKeyActionListHeaders([]);

        return $this->agoalObjectiveKeyActionListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询企业下指定个人目标的所有进展
     *  *
     * @param AgoalObjectiveProgressListRequest $request AgoalObjectiveProgressListRequest
     * @param AgoalObjectiveProgressListHeaders $headers AgoalObjectiveProgressListHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalObjectiveProgressListResponse AgoalObjectiveProgressListResponse
     */
    public function agoalObjectiveProgressListWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->objectiveId)) {
            $query['objectiveId'] = $request->objectiveId;
        }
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
            'action' => 'AgoalObjectiveProgressList',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/objectives/progresses/lists',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalObjectiveProgressListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询企业下指定个人目标的所有进展
     *  *
     * @param AgoalObjectiveProgressListRequest $request AgoalObjectiveProgressListRequest
     *
     * @return AgoalObjectiveProgressListResponse AgoalObjectiveProgressListResponse
     */
    public function agoalObjectiveProgressList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalObjectiveProgressListHeaders([]);

        return $this->agoalObjectiveProgressListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询企业下目标规则列表
     *  *
     * @param AgoalObjectiveRuleListRequest $request AgoalObjectiveRuleListRequest
     * @param AgoalObjectiveRuleListHeaders $headers AgoalObjectiveRuleListHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalObjectiveRuleListResponse AgoalObjectiveRuleListResponse
     */
    public function agoalObjectiveRuleListWithOptions($request, $headers, $runtime)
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
            'action' => 'AgoalObjectiveRuleList',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/objectiveRuleLists/query',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalObjectiveRuleListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询企业下目标规则列表
     *  *
     * @param AgoalObjectiveRuleListRequest $request AgoalObjectiveRuleListRequest
     *
     * @return AgoalObjectiveRuleListResponse AgoalObjectiveRuleListResponse
     */
    public function agoalObjectiveRuleList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalObjectiveRuleListHeaders([]);

        return $this->agoalObjectiveRuleListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取Agoal目标规则下的周期列表
     *  *
     * @param AgoalObjectiveRulePeriodListRequest $request AgoalObjectiveRulePeriodListRequest
     * @param AgoalObjectiveRulePeriodListHeaders $headers AgoalObjectiveRulePeriodListHeaders
     * @param RuntimeOptions                      $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalObjectiveRulePeriodListResponse AgoalObjectiveRulePeriodListResponse
     */
    public function agoalObjectiveRulePeriodListWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->objectiveRuleId)) {
            $query['objectiveRuleId'] = $request->objectiveRuleId;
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
            'action' => 'AgoalObjectiveRulePeriodList',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/objectiveRules/periodLists',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalObjectiveRulePeriodListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取Agoal目标规则下的周期列表
     *  *
     * @param AgoalObjectiveRulePeriodListRequest $request AgoalObjectiveRulePeriodListRequest
     *
     * @return AgoalObjectiveRulePeriodListResponse AgoalObjectiveRulePeriodListResponse
     */
    public function agoalObjectiveRulePeriodList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalObjectiveRulePeriodListHeaders([]);

        return $this->agoalObjectiveRulePeriodListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取 Agoal 组织目标列表
     *  *
     * @param AgoalOrgObjectiveListRequest $request AgoalOrgObjectiveListRequest
     * @param AgoalOrgObjectiveListHeaders $headers AgoalOrgObjectiveListHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalOrgObjectiveListResponse AgoalOrgObjectiveListResponse
     */
    public function agoalOrgObjectiveListWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->dingTeamId)) {
            $query['dingTeamId'] = $request->dingTeamId;
        }
        if (!Utils::isUnset($request->pageNumber)) {
            $query['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->periodId)) {
            $query['periodId'] = $request->periodId;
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
            'action' => 'AgoalOrgObjectiveList',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/orgObjectives/list',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalOrgObjectiveListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取 Agoal 组织目标列表
     *  *
     * @param AgoalOrgObjectiveListRequest $request AgoalOrgObjectiveListRequest
     *
     * @return AgoalOrgObjectiveListResponse AgoalOrgObjectiveListResponse
     */
    public function agoalOrgObjectiveList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalOrgObjectiveListHeaders([]);

        return $this->agoalOrgObjectiveListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询组织目标详情
     *  *
     * @param AgoalOrgObjectiveQueryRequest $request AgoalOrgObjectiveQueryRequest
     * @param AgoalOrgObjectiveQueryHeaders $headers AgoalOrgObjectiveQueryHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalOrgObjectiveQueryResponse AgoalOrgObjectiveQueryResponse
     */
    public function agoalOrgObjectiveQueryWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->objectiveId)) {
            $query['objectiveId'] = $request->objectiveId;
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
            'action' => 'AgoalOrgObjectiveQuery',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/orgObjectives',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalOrgObjectiveQueryResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询组织目标详情
     *  *
     * @param AgoalOrgObjectiveQueryRequest $request AgoalOrgObjectiveQueryRequest
     *
     * @return AgoalOrgObjectiveQueryResponse AgoalOrgObjectiveQueryResponse
     */
    public function agoalOrgObjectiveQuery($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalOrgObjectiveQueryHeaders([]);

        return $this->agoalOrgObjectiveQueryWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取Agoal目标规则列表
     *  *
     * @param AgoalOrgObjectiveRuleListRequest $request AgoalOrgObjectiveRuleListRequest
     * @param AgoalOrgObjectiveRuleListHeaders $headers AgoalOrgObjectiveRuleListHeaders
     * @param RuntimeOptions                   $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalOrgObjectiveRuleListResponse AgoalOrgObjectiveRuleListResponse
     */
    public function agoalOrgObjectiveRuleListWithOptions($request, $headers, $runtime)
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
            'action' => 'AgoalOrgObjectiveRuleList',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/objectiveRules/lists',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalOrgObjectiveRuleListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取Agoal目标规则列表
     *  *
     * @param AgoalOrgObjectiveRuleListRequest $request AgoalOrgObjectiveRuleListRequest
     *
     * @return AgoalOrgObjectiveRuleListResponse AgoalOrgObjectiveRuleListResponse
     */
    public function agoalOrgObjectiveRuleList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalOrgObjectiveRuleListHeaders([]);

        return $this->agoalOrgObjectiveRuleListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询某个考核计划的部门得分
     *  *
     * @param AgoalOrgPerfDocQueryRequest $request AgoalOrgPerfDocQueryRequest
     * @param AgoalOrgPerfDocQueryHeaders $headers AgoalOrgPerfDocQueryHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalOrgPerfDocQueryResponse AgoalOrgPerfDocQueryResponse
     */
    public function agoalOrgPerfDocQueryWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->pageNumber)) {
            $query['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->planId)) {
            $query['planId'] = $request->planId;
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
            'action' => 'AgoalOrgPerfDocQuery',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/org_perf/documents/query',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalOrgPerfDocQueryResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询某个考核计划的部门得分
     *  *
     * @param AgoalOrgPerfDocQueryRequest $request AgoalOrgPerfDocQueryRequest
     *
     * @return AgoalOrgPerfDocQueryResponse AgoalOrgPerfDocQueryResponse
     */
    public function agoalOrgPerfDocQuery($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalOrgPerfDocQueryHeaders([]);

        return $this->agoalOrgPerfDocQueryWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询企业下的所有考核计划
     *  *
     * @param AgoalOrgPerfPlanQueryRequest $request AgoalOrgPerfPlanQueryRequest
     * @param AgoalOrgPerfPlanQueryHeaders $headers AgoalOrgPerfPlanQueryHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalOrgPerfPlanQueryResponse AgoalOrgPerfPlanQueryResponse
     */
    public function agoalOrgPerfPlanQueryWithOptions($request, $headers, $runtime)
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
            'action' => 'AgoalOrgPerfPlanQuery',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/org_perf/plans/query',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalOrgPerfPlanQueryResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询企业下的所有考核计划
     *  *
     * @param AgoalOrgPerfPlanQueryRequest $request AgoalOrgPerfPlanQueryRequest
     *
     * @return AgoalOrgPerfPlanQueryResponse AgoalOrgPerfPlanQueryResponse
     */
    public function agoalOrgPerfPlanQuery($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalOrgPerfPlanQueryHeaders([]);

        return $this->agoalOrgPerfPlanQueryWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建考核任务
     *  *
     * @param AgoalPerfTaskCreateRequest $request AgoalPerfTaskCreateRequest
     * @param AgoalPerfTaskCreateHeaders $headers AgoalPerfTaskCreateHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalPerfTaskCreateResponse AgoalPerfTaskCreateResponse
     */
    public function agoalPerfTaskCreateWithOptions($request, $headers, $runtime)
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
            'action' => 'AgoalPerfTaskCreate',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/perfTasks',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalPerfTaskCreateResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建考核任务
     *  *
     * @param AgoalPerfTaskCreateRequest $request AgoalPerfTaskCreateRequest
     *
     * @return AgoalPerfTaskCreateResponse AgoalPerfTaskCreateResponse
     */
    public function agoalPerfTaskCreate($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalPerfTaskCreateHeaders([]);

        return $this->agoalPerfTaskCreateWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新考核任务
     *  *
     * @param AgoalPerfTaskUpdateRequest $request AgoalPerfTaskUpdateRequest
     * @param AgoalPerfTaskUpdateHeaders $headers AgoalPerfTaskUpdateHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalPerfTaskUpdateResponse AgoalPerfTaskUpdateResponse
     */
    public function agoalPerfTaskUpdateWithOptions($request, $headers, $runtime)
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
            'action' => 'AgoalPerfTaskUpdate',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/perfTasks',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalPerfTaskUpdateResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新考核任务
     *  *
     * @param AgoalPerfTaskUpdateRequest $request AgoalPerfTaskUpdateRequest
     *
     * @return AgoalPerfTaskUpdateResponse AgoalPerfTaskUpdateResponse
     */
    public function agoalPerfTaskUpdate($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalPerfTaskUpdateHeaders([]);

        return $this->agoalPerfTaskUpdateWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取 Agoal 周期列表
     *  *
     * @param AgoalPeriodListRequest $tmpReq  AgoalPeriodListRequest
     * @param AgoalPeriodListHeaders $headers AgoalPeriodListHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalPeriodListResponse AgoalPeriodListResponse
     */
    public function agoalPeriodListWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new AgoalPeriodListShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->body)) {
            $request->bodyShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->body, 'body', 'json');
        }
        $query = [];
        if (!Utils::isUnset($request->bodyShrink)) {
            $query['body'] = $request->bodyShrink;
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
            'action' => 'AgoalPeriodList',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/periods/list',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalPeriodListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取 Agoal 周期列表
     *  *
     * @param AgoalPeriodListRequest $request AgoalPeriodListRequest
     *
     * @return AgoalPeriodListResponse AgoalPeriodListResponse
     */
    public function agoalPeriodList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalPeriodListHeaders([]);

        return $this->agoalPeriodListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary Agoal消息发送
     *  *
     * @param AgoalSendMessageRequest $request AgoalSendMessageRequest
     * @param AgoalSendMessageHeaders $headers AgoalSendMessageHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalSendMessageResponse AgoalSendMessageResponse
     */
    public function agoalSendMessageWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->mobileUrl)) {
            $body['mobileUrl'] = $request->mobileUrl;
        }
        if (!Utils::isUnset($request->params)) {
            $body['params'] = $request->params;
        }
        if (!Utils::isUnset($request->pcUrl)) {
            $body['pcUrl'] = $request->pcUrl;
        }
        if (!Utils::isUnset($request->sourceDingUserId)) {
            $body['sourceDingUserId'] = $request->sourceDingUserId;
        }
        if (!Utils::isUnset($request->targetDingUserIds)) {
            $body['targetDingUserIds'] = $request->targetDingUserIds;
        }
        if (!Utils::isUnset($request->templateId)) {
            $body['templateId'] = $request->templateId;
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
            'action' => 'AgoalSendMessage',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/messages/send',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalSendMessageResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary Agoal消息发送
     *  *
     * @param AgoalSendMessageRequest $request AgoalSendMessageRequest
     *
     * @return AgoalSendMessageResponse AgoalSendMessageResponse
     */
    public function agoalSendMessage($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalSendMessageHeaders([]);

        return $this->agoalSendMessageWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取Agoal管理员列表
     *  *
     * @param AgoalUserAdminListRequest $request AgoalUserAdminListRequest
     * @param AgoalUserAdminListHeaders $headers AgoalUserAdminListHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalUserAdminListResponse AgoalUserAdminListResponse
     */
    public function agoalUserAdminListWithOptions($request, $headers, $runtime)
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
            'action' => 'AgoalUserAdminList',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/administrators/lists',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalUserAdminListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取Agoal管理员列表
     *  *
     * @param AgoalUserAdminListRequest $request AgoalUserAdminListRequest
     *
     * @return AgoalUserAdminListResponse AgoalUserAdminListResponse
     */
    public function agoalUserAdminList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalUserAdminListHeaders([]);

        return $this->agoalUserAdminListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary Agoal用户目标列表
     *  *
     * @param AgoalUserObjectiveListRequest $request AgoalUserObjectiveListRequest
     * @param AgoalUserObjectiveListHeaders $headers AgoalUserObjectiveListHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalUserObjectiveListResponse AgoalUserObjectiveListResponse
     */
    public function agoalUserObjectiveListWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->dingUserId)) {
            $body['dingUserId'] = $request->dingUserId;
        }
        if (!Utils::isUnset($request->objectiveRuleId)) {
            $body['objectiveRuleId'] = $request->objectiveRuleId;
        }
        if (!Utils::isUnset($request->periodIds)) {
            $body['periodIds'] = $request->periodIds;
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
            'action' => 'AgoalUserObjectiveList',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/users/objectiveLists/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalUserObjectiveListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary Agoal用户目标列表
     *  *
     * @param AgoalUserObjectiveListRequest $request AgoalUserObjectiveListRequest
     *
     * @return AgoalUserObjectiveListResponse AgoalUserObjectiveListResponse
     */
    public function agoalUserObjectiveList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalUserObjectiveListHeaders([]);

        return $this->agoalUserObjectiveListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取Agoal子管理员列表
     *  *
     * @param AgoalUserSubAdminListRequest $request AgoalUserSubAdminListRequest
     * @param AgoalUserSubAdminListHeaders $headers AgoalUserSubAdminListHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return AgoalUserSubAdminListResponse AgoalUserSubAdminListResponse
     */
    public function agoalUserSubAdminListWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->funcPermissionGroup)) {
            $query['funcPermissionGroup'] = $request->funcPermissionGroup;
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
            'action' => 'AgoalUserSubAdminList',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/administrators/sub/lists',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AgoalUserSubAdminListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取Agoal子管理员列表
     *  *
     * @param AgoalUserSubAdminListRequest $request AgoalUserSubAdminListRequest
     *
     * @return AgoalUserSubAdminListResponse AgoalUserSubAdminListResponse
     */
    public function agoalUserSubAdminList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AgoalUserSubAdminListHeaders([]);

        return $this->agoalUserSubAdminListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取部门下的维度和指标id
     *  *
     * @param GetDeptScoreCardIndicatorRequest $request GetDeptScoreCardIndicatorRequest
     * @param GetDeptScoreCardIndicatorHeaders $headers GetDeptScoreCardIndicatorHeaders
     * @param RuntimeOptions                   $runtime runtime options for this request RuntimeOptions
     *
     * @return GetDeptScoreCardIndicatorResponse GetDeptScoreCardIndicatorResponse
     */
    public function getDeptScoreCardIndicatorWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->dingTeamId)) {
            $query['dingTeamId'] = $request->dingTeamId;
        }
        if (!Utils::isUnset($request->selectedTime)) {
            $query['selectedTime'] = $request->selectedTime;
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
            'action' => 'GetDeptScoreCardIndicator',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/scorecards/departments/indicators',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetDeptScoreCardIndicatorResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取部门下的维度和指标id
     *  *
     * @param GetDeptScoreCardIndicatorRequest $request GetDeptScoreCardIndicatorRequest
     *
     * @return GetDeptScoreCardIndicatorResponse GetDeptScoreCardIndicatorResponse
     */
    public function getDeptScoreCardIndicator($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetDeptScoreCardIndicatorHeaders([]);

        return $this->getDeptScoreCardIndicatorWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取指标详情
     *  *
     * @param GetIndicatorDetailRequest $request GetIndicatorDetailRequest
     * @param GetIndicatorDetailHeaders $headers GetIndicatorDetailHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return GetIndicatorDetailResponse GetIndicatorDetailResponse
     */
    public function getIndicatorDetailWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->indicatorId)) {
            $query['indicatorId'] = $request->indicatorId;
        }
        if (!Utils::isUnset($request->monthNum)) {
            $query['monthNum'] = $request->monthNum;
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
            'action' => 'GetIndicatorDetail',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/scorecards/indicators/details',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetIndicatorDetailResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取指标详情
     *  *
     * @param GetIndicatorDetailRequest $request GetIndicatorDetailRequest
     *
     * @return GetIndicatorDetailResponse GetIndicatorDetailResponse
     */
    public function getIndicatorDetail($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetIndicatorDetailHeaders([]);

        return $this->getIndicatorDetailWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询企业下个人目标详情
     *  *
     * @param GetObjectiveDetailRequest $request GetObjectiveDetailRequest
     * @param GetObjectiveDetailHeaders $headers GetObjectiveDetailHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return GetObjectiveDetailResponse GetObjectiveDetailResponse
     */
    public function getObjectiveDetailWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->objectiveId)) {
            $query['objectiveId'] = $request->objectiveId;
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
            'action' => 'GetObjectiveDetail',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/objectives/details',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetObjectiveDetailResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询企业下个人目标详情
     *  *
     * @param GetObjectiveDetailRequest $request GetObjectiveDetailRequest
     *
     * @return GetObjectiveDetailResponse GetObjectiveDetailResponse
     */
    public function getObjectiveDetail($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetObjectiveDetailHeaders([]);

        return $this->getObjectiveDetailWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询企业下单个目标规则详情
     *  *
     * @param GetObjectiveRuleDetailRequest $request GetObjectiveRuleDetailRequest
     * @param GetObjectiveRuleDetailHeaders $headers GetObjectiveRuleDetailHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return GetObjectiveRuleDetailResponse GetObjectiveRuleDetailResponse
     */
    public function getObjectiveRuleDetailWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->objectiveRuleId)) {
            $query['objectiveRuleId'] = $request->objectiveRuleId;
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
            'action' => 'GetObjectiveRuleDetail',
            'version' => 'agoal_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/agoal/objectiveRules/details',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetObjectiveRuleDetailResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询企业下单个目标规则详情
     *  *
     * @param GetObjectiveRuleDetailRequest $request GetObjectiveRuleDetailRequest
     *
     * @return GetObjectiveRuleDetailResponse GetObjectiveRuleDetailResponse
     */
    public function getObjectiveRuleDetail($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetObjectiveRuleDetailHeaders([]);

        return $this->getObjectiveRuleDetailWithOptions($request, $headers, $runtime);
    }
}
