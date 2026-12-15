<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0;

use AlibabaCloud\OpenApiUtil\OpenApiUtilClient;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\AnalyzeSubjectTransactionRiskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\AnalyzeSubjectTransactionRiskRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\AnalyzeSubjectTransactionRiskResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\AsyncCreateContractAnalysisHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\AsyncCreateContractAnalysisRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\AsyncCreateContractAnalysisResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CancelContractReviewHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CancelContractReviewRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CancelContractReviewResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CancelReviewOrderHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CancelReviewOrderRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CancelReviewOrderResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CheckEsignFileHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CheckEsignFileRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CheckEsignFileResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\ConfirmContractReviewHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\ConfirmContractReviewRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\ConfirmContractReviewResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\ConfirmContractReviewShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\ContractAiReviewResultNotifyHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\ContractAiReviewResultNotifyRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\ContractAiReviewResultNotifyResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\ContractBenefitConsumeHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\ContractBenefitConsumeRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\ContractBenefitConsumeResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateChecklistRuleHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateChecklistRuleRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateChecklistRuleResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateChecklistRuleShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractAppsCompareTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractAppsCompareTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractAppsCompareTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractAppsExtractTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractAppsExtractTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractAppsExtractTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractAppsReviewTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractAppsReviewTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractAppsReviewTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractAppsTermsExtractEaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractAppsTermsExtractEaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractAppsTermsExtractEaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractCompareTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractCompareTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractCompareTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractExtractTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractExtractTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractExtractTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractReviewHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractReviewRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractReviewResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractReviewTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractReviewTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateContractReviewTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateReviewChecklistHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateReviewChecklistRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateReviewChecklistResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateReviewChecklistShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateSignFlowHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateSignFlowRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateSignFlowResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateProcessTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateProcessTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateProcessTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\DeleteChecklistRuleHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\DeleteChecklistRuleRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\DeleteChecklistRuleResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\DeleteReviewChecklistHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\DeleteReviewChecklistRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\DeleteReviewChecklistResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\EsignQueryApprovalInfoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\EsignQueryApprovalInfoRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\EsignQueryApprovalInfoResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\EsignQueryGrantInfoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\EsignQueryGrantInfoRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\EsignQueryGrantInfoResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\EsignQueryIdentityByTicketHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\EsignQueryIdentityByTicketRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\EsignQueryIdentityByTicketResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\EsignSyncEventHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\EsignSyncEventRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\EsignSyncEventResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\EsignUserVerifyHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\EsignUserVerifyRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\EsignUserVerifyResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\FinishReviewOrderHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\FinishReviewOrderRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\FinishReviewOrderResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetAsyncCreateContractAnalysisHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetAsyncCreateContractAnalysisRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetAsyncCreateContractAnalysisResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractAnalysisResultHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractAnalysisResultRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractAnalysisResultResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractReviewBenefitHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractReviewBenefitRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractReviewBenefitResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractReviewResultHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractReviewResultRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractReviewResultResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractReviewResultsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractReviewResultShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractReviewResultsRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractReviewResultsResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractReviewStatusHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractReviewStatusRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractReviewStatusResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractSubjectRiskResultHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractSubjectRiskResultRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetContractSubjectRiskResultResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetFileDownloadUrlHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetFileDownloadUrlRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetFileDownloadUrlResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetReviewChecklistHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetReviewChecklistRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\GetReviewChecklistResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\ListReviewChecklistsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\ListReviewChecklistsRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\ListReviewChecklistsResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\OpenEsignFreeTrailHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\OpenEsignFreeTrailRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\OpenEsignFreeTrailResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryAdvancedContractVersionHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryAdvancedContractVersionRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryAdvancedContractVersionResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractAppsCompareResultHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractAppsCompareResultRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractAppsCompareResultResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractAppsExtractResultHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractAppsExtractResultRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractAppsExtractResultResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractAppsReviewResultHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractAppsReviewResultRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractAppsReviewResultResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractAppsTermsExtractResultHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractAppsTermsExtractResultRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractAppsTermsExtractResultResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractCompareListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractCompareListRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractCompareListResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractCompareResultHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractCompareResultRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractCompareResultResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractExtractResultHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractExtractResultRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractExtractResultResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractReviewResultHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractReviewResultRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractReviewResultResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractSignInfoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractSignInfoRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryContractSignInfoResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryFileProcessResultHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryFileProcessResultRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryFileProcessResultResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QuerySignFlowDetailHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QuerySignFlowDetailRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QuerySignFlowDetailResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QuerySignTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QuerySignTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QuerySignTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QuerySubjectPublicRiskRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QuerySubjectPublicRiskResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplateDetailHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplateDetailRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplateDetailResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplatesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplatesRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplatesResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\SearchFileKeywordPositionsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\SearchFileKeywordPositionsRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\SearchFileKeywordPositionsResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\SendContractCardHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\SendContractCardRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\SendContractCardResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\SyncSignEventHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\SyncSignEventRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\SyncSignEventResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\SyncSignEventShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\UpdateChecklistRuleHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\UpdateChecklistRuleRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\UpdateChecklistRuleResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\UpdateReviewChecklistHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\UpdateReviewChecklistRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\UpdateReviewChecklistResponse;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\UpdateReviewChecklistShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\UploadContractReviewByUrlHeaders;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\UploadContractReviewByUrlRequest;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\UploadContractReviewByUrlResponse;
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
     * @summary 相对方交易风险分析
     *  *
     * @param AnalyzeSubjectTransactionRiskRequest $request AnalyzeSubjectTransactionRiskRequest
     * @param AnalyzeSubjectTransactionRiskHeaders $headers AnalyzeSubjectTransactionRiskHeaders
     * @param RuntimeOptions                       $runtime runtime options for this request RuntimeOptions
     *
     * @return AnalyzeSubjectTransactionRiskResponse AnalyzeSubjectTransactionRiskResponse
     */
    public function analyzeSubjectTransactionRiskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->contractId)) {
            $query['contractId'] = $request->contractId;
        }
        if (!Utils::isUnset($request->corpId)) {
            $query['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->historyEndTime)) {
            $query['historyEndTime'] = $request->historyEndTime;
        }
        if (!Utils::isUnset($request->historyStartTime)) {
            $query['historyStartTime'] = $request->historyStartTime;
        }
        if (!Utils::isUnset($request->staffId)) {
            $query['staffId'] = $request->staffId;
        }
        if (!Utils::isUnset($request->subjectUniqueCode)) {
            $query['subjectUniqueCode'] = $request->subjectUniqueCode;
        }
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
            'action' => 'AnalyzeSubjectTransactionRisk',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/subjects/transaction-risks/analyze',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AnalyzeSubjectTransactionRiskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 相对方交易风险分析
     *  *
     * @param AnalyzeSubjectTransactionRiskRequest $request AnalyzeSubjectTransactionRiskRequest
     *
     * @return AnalyzeSubjectTransactionRiskResponse AnalyzeSubjectTransactionRiskResponse
     */
    public function analyzeSubjectTransactionRisk($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AnalyzeSubjectTransactionRiskHeaders([]);

        return $this->analyzeSubjectTransactionRiskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 异步发起合同解析
     *  *
     * @param AsyncCreateContractAnalysisRequest $request AsyncCreateContractAnalysisRequest
     * @param AsyncCreateContractAnalysisHeaders $headers AsyncCreateContractAnalysisHeaders
     * @param RuntimeOptions                     $runtime runtime options for this request RuntimeOptions
     *
     * @return AsyncCreateContractAnalysisResponse AsyncCreateContractAnalysisResponse
     */
    public function asyncCreateContractAnalysisWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->fileInfo)) {
            $body['fileInfo'] = $request->fileInfo;
        }
        if (!Utils::isUnset($request->originatorUserId)) {
            $body['originatorUserId'] = $request->originatorUserId;
        }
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
            'action' => 'AsyncCreateContractAnalysis',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/review/asyncCreateContractAnalysis',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AsyncCreateContractAnalysisResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 异步发起合同解析
     *  *
     * @param AsyncCreateContractAnalysisRequest $request AsyncCreateContractAnalysisRequest
     *
     * @return AsyncCreateContractAnalysisResponse AsyncCreateContractAnalysisResponse
     */
    public function asyncCreateContractAnalysis($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AsyncCreateContractAnalysisHeaders([]);

        return $this->asyncCreateContractAnalysisWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 智能法务取消合同审查
     *  *
     * @param CancelContractReviewRequest $request CancelContractReviewRequest
     * @param CancelContractReviewHeaders $headers CancelContractReviewHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return CancelContractReviewResponse CancelContractReviewResponse
     */
    public function cancelContractReviewWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->reviewType)) {
            $body['reviewType'] = $request->reviewType;
        }
        if (!Utils::isUnset($request->taskId)) {
            $body['taskId'] = $request->taskId;
        }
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
            'action' => 'CancelContractReview',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/review/cancel',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CancelContractReviewResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 智能法务取消合同审查
     *  *
     * @param CancelContractReviewRequest $request CancelContractReviewRequest
     *
     * @return CancelContractReviewResponse CancelContractReviewResponse
     */
    public function cancelContractReview($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CancelContractReviewHeaders([]);

        return $this->cancelContractReviewWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 取消审查工单接口
     *  *
     * @param CancelReviewOrderRequest $request CancelReviewOrderRequest
     * @param CancelReviewOrderHeaders $headers CancelReviewOrderHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return CancelReviewOrderResponse CancelReviewOrderResponse
     */
    public function cancelReviewOrderWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->endFiles)) {
            $body['endFiles'] = $request->endFiles;
        }
        if (!Utils::isUnset($request->extension)) {
            $body['extension'] = $request->extension;
        }
        if (!Utils::isUnset($request->orderId)) {
            $body['orderId'] = $request->orderId;
        }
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
            'action' => 'CancelReviewOrder',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/reviews/cancel',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CancelReviewOrderResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 取消审查工单接口
     *  *
     * @param CancelReviewOrderRequest $request CancelReviewOrderRequest
     *
     * @return CancelReviewOrderResponse CancelReviewOrderResponse
     */
    public function cancelReviewOrder($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CancelReviewOrderHeaders([]);

        return $this->cancelReviewOrderWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询esign文件是否正常
     *  *
     * @param CheckEsignFileRequest $request CheckEsignFileRequest
     * @param CheckEsignFileHeaders $headers CheckEsignFileHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return CheckEsignFileResponse CheckEsignFileResponse
     */
    public function checkEsignFileWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->corpId)) {
            $body['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->fileId)) {
            $body['fileId'] = $request->fileId;
        }
        if (!Utils::isUnset($request->spaceId)) {
            $body['spaceId'] = $request->spaceId;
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
            'action' => 'CheckEsignFile',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/esignFiles/check',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CheckEsignFileResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询esign文件是否正常
     *  *
     * @param CheckEsignFileRequest $request CheckEsignFileRequest
     *
     * @return CheckEsignFileResponse CheckEsignFileResponse
     */
    public function checkEsignFile($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CheckEsignFileHeaders([]);

        return $this->checkEsignFileWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 确认发起合同审查
     *  *
     * @param ConfirmContractReviewRequest $tmpReq  ConfirmContractReviewRequest
     * @param ConfirmContractReviewHeaders $headers ConfirmContractReviewHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return ConfirmContractReviewResponse ConfirmContractReviewResponse
     */
    public function confirmContractReviewWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new ConfirmContractReviewShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->customRules)) {
            $request->customRulesShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->customRules, 'custom_rules', 'json');
        }
        $body = [];
        if (!Utils::isUnset($request->action)) {
            $body['action'] = $request->action;
        }
        if (!Utils::isUnset($request->checklistId)) {
            $body['checklist_id'] = $request->checklistId;
        }
        if (!Utils::isUnset($request->contractType)) {
            $body['contract_type'] = $request->contractType;
        }
        if (!Utils::isUnset($request->customRulesShrink)) {
            $body['custom_rules'] = $request->customRulesShrink;
        }
        if (!Utils::isUnset($request->reviewId)) {
            $body['review_id'] = $request->reviewId;
        }
        if (!Utils::isUnset($request->scale)) {
            $body['scale'] = $request->scale;
        }
        if (!Utils::isUnset($request->sessionId)) {
            $body['session_id'] = $request->sessionId;
        }
        if (!Utils::isUnset($request->standpoint)) {
            $body['standpoint'] = $request->standpoint;
        }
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
            'action' => 'ConfirmContractReview',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/api/review/confirm',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ConfirmContractReviewResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 确认发起合同审查
     *  *
     * @param ConfirmContractReviewRequest $request ConfirmContractReviewRequest
     *
     * @return ConfirmContractReviewResponse ConfirmContractReviewResponse
     */
    public function confirmContractReview($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ConfirmContractReviewHeaders([]);

        return $this->confirmContractReviewWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary ai合同审查结果回调
     *  *
     * @param ContractAiReviewResultNotifyRequest $request ContractAiReviewResultNotifyRequest
     * @param ContractAiReviewResultNotifyHeaders $headers ContractAiReviewResultNotifyHeaders
     * @param RuntimeOptions                      $runtime runtime options for this request RuntimeOptions
     *
     * @return ContractAiReviewResultNotifyResponse ContractAiReviewResultNotifyResponse
     */
    public function contractAiReviewResultNotifyWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->annotations)) {
            $body['annotations'] = $request->annotations;
        }
        if (!Utils::isUnset($request->contractAiReviewCorpId)) {
            $body['contractAiReviewCorpId'] = $request->contractAiReviewCorpId;
        }
        if (!Utils::isUnset($request->contractAiReviewId)) {
            $body['contractAiReviewId'] = $request->contractAiReviewId;
        }
        if (!Utils::isUnset($request->errorCode)) {
            $body['errorCode'] = $request->errorCode;
        }
        if (!Utils::isUnset($request->errorMsg)) {
            $body['errorMsg'] = $request->errorMsg;
        }
        if (!Utils::isUnset($request->extension)) {
            $body['extension'] = $request->extension;
        }
        if (!Utils::isUnset($request->success)) {
            $body['success'] = $request->success;
        }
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
            'action' => 'ContractAiReviewResultNotify',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/aiReviews/results/notify',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ContractAiReviewResultNotifyResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary ai合同审查结果回调
     *  *
     * @param ContractAiReviewResultNotifyRequest $request ContractAiReviewResultNotifyRequest
     *
     * @return ContractAiReviewResultNotifyResponse ContractAiReviewResultNotifyResponse
     */
    public function contractAiReviewResultNotify($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ContractAiReviewResultNotifyHeaders([]);

        return $this->contractAiReviewResultNotifyWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 合同权益核销
     *  *
     * @param ContractBenefitConsumeRequest $request ContractBenefitConsumeRequest
     * @param ContractBenefitConsumeHeaders $headers ContractBenefitConsumeHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return ContractBenefitConsumeResponse ContractBenefitConsumeResponse
     */
    public function contractBenefitConsumeWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->benefitPoint)) {
            $body['benefitPoint'] = $request->benefitPoint;
        }
        if (!Utils::isUnset($request->bizRequestId)) {
            $body['bizRequestId'] = $request->bizRequestId;
        }
        if (!Utils::isUnset($request->consumeQuota)) {
            $body['consumeQuota'] = $request->consumeQuota;
        }
        if (!Utils::isUnset($request->corpId)) {
            $body['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->extParams)) {
            $body['extParams'] = $request->extParams;
        }
        if (!Utils::isUnset($request->isvCorpId)) {
            $body['isvCorpId'] = $request->isvCorpId;
        }
        if (!Utils::isUnset($request->optUnionId)) {
            $body['optUnionId'] = $request->optUnionId;
        }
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
            'action' => 'ContractBenefitConsume',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/benefits/consume',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ContractBenefitConsumeResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 合同权益核销
     *  *
     * @param ContractBenefitConsumeRequest $request ContractBenefitConsumeRequest
     *
     * @return ContractBenefitConsumeResponse ContractBenefitConsumeResponse
     */
    public function contractBenefitConsume($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ContractBenefitConsumeHeaders([]);

        return $this->contractBenefitConsumeWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 在审查清单里创建自定义规则
     *  *
     * @param string                     $checklistId
     * @param CreateChecklistRuleRequest $tmpReq      CreateChecklistRuleRequest
     * @param CreateChecklistRuleHeaders $headers     CreateChecklistRuleHeaders
     * @param RuntimeOptions             $runtime     runtime options for this request RuntimeOptions
     *
     * @return CreateChecklistRuleResponse CreateChecklistRuleResponse
     */
    public function createChecklistRuleWithOptions($checklistId, $tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new CreateChecklistRuleShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->items)) {
            $request->itemsShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->items, 'items', 'json');
        }
        $body = [];
        if (!Utils::isUnset($request->contractType)) {
            $body['contract_type'] = $request->contractType;
        }
        if (!Utils::isUnset($request->corpId)) {
            $body['corp_id'] = $request->corpId;
        }
        if (!Utils::isUnset($request->description)) {
            $body['description'] = $request->description;
        }
        if (!Utils::isUnset($request->itemsShrink)) {
            $body['items'] = $request->itemsShrink;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->riskLevel)) {
            $body['risk_level'] = $request->riskLevel;
        }
        if (!Utils::isUnset($request->standpoint)) {
            $body['standpoint'] = $request->standpoint;
        }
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
            'action' => 'CreateChecklistRule',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/api/review-rules/checklists/' . $checklistId . '/rules',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateChecklistRuleResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 在审查清单里创建自定义规则
     *  *
     * @param string                     $checklistId
     * @param CreateChecklistRuleRequest $request     CreateChecklistRuleRequest
     *
     * @return CreateChecklistRuleResponse CreateChecklistRuleResponse
     */
    public function createChecklistRule($checklistId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateChecklistRuleHeaders([]);

        return $this->createChecklistRuleWithOptions($checklistId, $request, $headers, $runtime);
    }

    /**
     * @summary 创建合同比对任务
     *  *
     * @param CreateContractAppsCompareTaskRequest $request CreateContractAppsCompareTaskRequest
     * @param CreateContractAppsCompareTaskHeaders $headers CreateContractAppsCompareTaskHeaders
     * @param RuntimeOptions                       $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateContractAppsCompareTaskResponse CreateContractAppsCompareTaskResponse
     */
    public function createContractAppsCompareTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->comparativeFile)) {
            $body['comparativeFile'] = $request->comparativeFile;
        }
        if (!Utils::isUnset($request->comparativeFileDownloadUrl)) {
            $body['comparativeFileDownloadUrl'] = $request->comparativeFileDownloadUrl;
        }
        if (!Utils::isUnset($request->comparativeFileName)) {
            $body['comparativeFileName'] = $request->comparativeFileName;
        }
        if (!Utils::isUnset($request->fileSource)) {
            $body['fileSource'] = $request->fileSource;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
        }
        if (!Utils::isUnset($request->standardFile)) {
            $body['standardFile'] = $request->standardFile;
        }
        if (!Utils::isUnset($request->standardFileDownloadUrl)) {
            $body['standardFileDownloadUrl'] = $request->standardFileDownloadUrl;
        }
        if (!Utils::isUnset($request->standardFileName)) {
            $body['standardFileName'] = $request->standardFileName;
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
            'action' => 'CreateContractAppsCompareTask',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/apps/comparisonTasks',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateContractAppsCompareTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建合同比对任务
     *  *
     * @param CreateContractAppsCompareTaskRequest $request CreateContractAppsCompareTaskRequest
     *
     * @return CreateContractAppsCompareTaskResponse CreateContractAppsCompareTaskResponse
     */
    public function createContractAppsCompareTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateContractAppsCompareTaskHeaders([]);

        return $this->createContractAppsCompareTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建合同提取任务
     *  *
     * @param CreateContractAppsExtractTaskRequest $request CreateContractAppsExtractTaskRequest
     * @param CreateContractAppsExtractTaskHeaders $headers CreateContractAppsExtractTaskHeaders
     * @param RuntimeOptions                       $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateContractAppsExtractTaskResponse CreateContractAppsExtractTaskResponse
     */
    public function createContractAppsExtractTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->contractFile)) {
            $body['contractFile'] = $request->contractFile;
        }
        if (!Utils::isUnset($request->contractFileDownloadUrl)) {
            $body['contractFileDownloadUrl'] = $request->contractFileDownloadUrl;
        }
        if (!Utils::isUnset($request->contractFileName)) {
            $body['contractFileName'] = $request->contractFileName;
        }
        if (!Utils::isUnset($request->extractKeys)) {
            $body['extractKeys'] = $request->extractKeys;
        }
        if (!Utils::isUnset($request->fileSource)) {
            $body['fileSource'] = $request->fileSource;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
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
            'action' => 'CreateContractAppsExtractTask',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/apps/extractTasks',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateContractAppsExtractTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建合同提取任务
     *  *
     * @param CreateContractAppsExtractTaskRequest $request CreateContractAppsExtractTaskRequest
     *
     * @return CreateContractAppsExtractTaskResponse CreateContractAppsExtractTaskResponse
     */
    public function createContractAppsExtractTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateContractAppsExtractTaskHeaders([]);

        return $this->createContractAppsExtractTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建合同审查任务
     *  *
     * @param CreateContractAppsReviewTaskRequest $request CreateContractAppsReviewTaskRequest
     * @param CreateContractAppsReviewTaskHeaders $headers CreateContractAppsReviewTaskHeaders
     * @param RuntimeOptions                      $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateContractAppsReviewTaskResponse CreateContractAppsReviewTaskResponse
     */
    public function createContractAppsReviewTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->contractFile)) {
            $body['contractFile'] = $request->contractFile;
        }
        if (!Utils::isUnset($request->contractFileDownloadUrl)) {
            $body['contractFileDownloadUrl'] = $request->contractFileDownloadUrl;
        }
        if (!Utils::isUnset($request->contractFileName)) {
            $body['contractFileName'] = $request->contractFileName;
        }
        if (!Utils::isUnset($request->fileSource)) {
            $body['fileSource'] = $request->fileSource;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
        }
        if (!Utils::isUnset($request->reviewCustomRules)) {
            $body['reviewCustomRules'] = $request->reviewCustomRules;
        }
        if (!Utils::isUnset($request->ruleType)) {
            $body['ruleType'] = $request->ruleType;
        }
        if (!Utils::isUnset($request->standpoint)) {
            $body['standpoint'] = $request->standpoint;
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
            'action' => 'CreateContractAppsReviewTask',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/apps/reviewTasks',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateContractAppsReviewTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建合同审查任务
     *  *
     * @param CreateContractAppsReviewTaskRequest $request CreateContractAppsReviewTaskRequest
     *
     * @return CreateContractAppsReviewTaskResponse CreateContractAppsReviewTaskResponse
     */
    public function createContractAppsReviewTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateContractAppsReviewTaskHeaders([]);

        return $this->createContractAppsReviewTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建合同条款抽取任务
     *  *
     * @param CreateContractAppsTermsExtractEaskRequest $request CreateContractAppsTermsExtractEaskRequest
     * @param CreateContractAppsTermsExtractEaskHeaders $headers CreateContractAppsTermsExtractEaskHeaders
     * @param RuntimeOptions                            $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateContractAppsTermsExtractEaskResponse CreateContractAppsTermsExtractEaskResponse
     */
    public function createContractAppsTermsExtractEaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->contractFile)) {
            $body['contractFile'] = $request->contractFile;
        }
        if (!Utils::isUnset($request->contractFileDownloadUrl)) {
            $body['contractFileDownloadUrl'] = $request->contractFileDownloadUrl;
        }
        if (!Utils::isUnset($request->contractFileName)) {
            $body['contractFileName'] = $request->contractFileName;
        }
        if (!Utils::isUnset($request->extractRules)) {
            $body['extractRules'] = $request->extractRules;
        }
        if (!Utils::isUnset($request->fileSource)) {
            $body['fileSource'] = $request->fileSource;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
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
            'action' => 'CreateContractAppsTermsExtractEask',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/apps/termsExtractTasks',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateContractAppsTermsExtractEaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建合同条款抽取任务
     *  *
     * @param CreateContractAppsTermsExtractEaskRequest $request CreateContractAppsTermsExtractEaskRequest
     *
     * @return CreateContractAppsTermsExtractEaskResponse CreateContractAppsTermsExtractEaskResponse
     */
    public function createContractAppsTermsExtractEask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateContractAppsTermsExtractEaskHeaders([]);

        return $this->createContractAppsTermsExtractEaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建合同比对任务
     *  *
     * @param CreateContractCompareTaskRequest $request CreateContractCompareTaskRequest
     * @param CreateContractCompareTaskHeaders $headers CreateContractCompareTaskHeaders
     * @param RuntimeOptions                   $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateContractCompareTaskResponse CreateContractCompareTaskResponse
     */
    public function createContractCompareTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->comparativeFile)) {
            $body['comparativeFile'] = $request->comparativeFile;
        }
        if (!Utils::isUnset($request->comparativeFileDownloadUrl)) {
            $body['comparativeFileDownloadUrl'] = $request->comparativeFileDownloadUrl;
        }
        if (!Utils::isUnset($request->comparativeFileName)) {
            $body['comparativeFileName'] = $request->comparativeFileName;
        }
        if (!Utils::isUnset($request->fileSource)) {
            $body['fileSource'] = $request->fileSource;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
        }
        if (!Utils::isUnset($request->standardFile)) {
            $body['standardFile'] = $request->standardFile;
        }
        if (!Utils::isUnset($request->standardFileDownloadUrl)) {
            $body['standardFileDownloadUrl'] = $request->standardFileDownloadUrl;
        }
        if (!Utils::isUnset($request->standardFileName)) {
            $body['standardFileName'] = $request->standardFileName;
        }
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
            'action' => 'CreateContractCompareTask',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/comparisonTasks',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateContractCompareTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建合同比对任务
     *  *
     * @param CreateContractCompareTaskRequest $request CreateContractCompareTaskRequest
     *
     * @return CreateContractCompareTaskResponse CreateContractCompareTaskResponse
     */
    public function createContractCompareTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateContractCompareTaskHeaders([]);

        return $this->createContractCompareTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建合同提取任务
     *  *
     * @param CreateContractExtractTaskRequest $request CreateContractExtractTaskRequest
     * @param CreateContractExtractTaskHeaders $headers CreateContractExtractTaskHeaders
     * @param RuntimeOptions                   $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateContractExtractTaskResponse CreateContractExtractTaskResponse
     */
    public function createContractExtractTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->contractFile)) {
            $body['contractFile'] = $request->contractFile;
        }
        if (!Utils::isUnset($request->contractFileDownloadUrl)) {
            $body['contractFileDownloadUrl'] = $request->contractFileDownloadUrl;
        }
        if (!Utils::isUnset($request->contractFileName)) {
            $body['contractFileName'] = $request->contractFileName;
        }
        if (!Utils::isUnset($request->extractKeys)) {
            $body['extractKeys'] = $request->extractKeys;
        }
        if (!Utils::isUnset($request->fileSource)) {
            $body['fileSource'] = $request->fileSource;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
        }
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
            'action' => 'CreateContractExtractTask',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/extractTasks',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateContractExtractTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建合同提取任务
     *  *
     * @param CreateContractExtractTaskRequest $request CreateContractExtractTaskRequest
     *
     * @return CreateContractExtractTaskResponse CreateContractExtractTaskResponse
     */
    public function createContractExtractTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateContractExtractTaskHeaders([]);

        return $this->createContractExtractTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 智能法务发起合同审查
     *  *
     * @param CreateContractReviewRequest $request CreateContractReviewRequest
     * @param CreateContractReviewHeaders $headers CreateContractReviewHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateContractReviewResponse CreateContractReviewResponse
     */
    public function createContractReviewWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->companyList)) {
            $body['companyList'] = $request->companyList;
        }
        if (!Utils::isUnset($request->customReviewRules)) {
            $body['customReviewRules'] = $request->customReviewRules;
        }
        if (!Utils::isUnset($request->fileInfo)) {
            $body['fileInfo'] = $request->fileInfo;
        }
        if (!Utils::isUnset($request->originatorUserId)) {
            $body['originatorUserId'] = $request->originatorUserId;
        }
        if (!Utils::isUnset($request->reviewPosition)) {
            $body['reviewPosition'] = $request->reviewPosition;
        }
        if (!Utils::isUnset($request->reviewResultType)) {
            $body['reviewResultType'] = $request->reviewResultType;
        }
        if (!Utils::isUnset($request->reviewType)) {
            $body['reviewType'] = $request->reviewType;
        }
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
            'action' => 'CreateContractReview',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/review/create',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateContractReviewResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 智能法务发起合同审查
     *  *
     * @param CreateContractReviewRequest $request CreateContractReviewRequest
     *
     * @return CreateContractReviewResponse CreateContractReviewResponse
     */
    public function createContractReview($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateContractReviewHeaders([]);

        return $this->createContractReviewWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建合同审查任务
     *  *
     * @param CreateContractReviewTaskRequest $request CreateContractReviewTaskRequest
     * @param CreateContractReviewTaskHeaders $headers CreateContractReviewTaskHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateContractReviewTaskResponse CreateContractReviewTaskResponse
     */
    public function createContractReviewTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->contractFile)) {
            $body['contractFile'] = $request->contractFile;
        }
        if (!Utils::isUnset($request->contractFileDownloadUrl)) {
            $body['contractFileDownloadUrl'] = $request->contractFileDownloadUrl;
        }
        if (!Utils::isUnset($request->contractFileName)) {
            $body['contractFileName'] = $request->contractFileName;
        }
        if (!Utils::isUnset($request->fileSource)) {
            $body['fileSource'] = $request->fileSource;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
        }
        if (!Utils::isUnset($request->reviewCustomRules)) {
            $body['reviewCustomRules'] = $request->reviewCustomRules;
        }
        if (!Utils::isUnset($request->ruleType)) {
            $body['ruleType'] = $request->ruleType;
        }
        if (!Utils::isUnset($request->standpoint)) {
            $body['standpoint'] = $request->standpoint;
        }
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
            'action' => 'CreateContractReviewTask',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/reviewTasks',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateContractReviewTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建合同审查任务
     *  *
     * @param CreateContractReviewTaskRequest $request CreateContractReviewTaskRequest
     *
     * @return CreateContractReviewTaskResponse CreateContractReviewTaskResponse
     */
    public function createContractReviewTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateContractReviewTaskHeaders([]);

        return $this->createContractReviewTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建自定义审查清单
     *  *
     * @param CreateReviewChecklistRequest $tmpReq  CreateReviewChecklistRequest
     * @param CreateReviewChecklistHeaders $headers CreateReviewChecklistHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateReviewChecklistResponse CreateReviewChecklistResponse
     */
    public function createReviewChecklistWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new CreateReviewChecklistShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->rules)) {
            $request->rulesShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->rules, 'rules', 'json');
        }
        $body = [];
        if (!Utils::isUnset($request->corpId)) {
            $body['corp_id'] = $request->corpId;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->rulesShrink)) {
            $body['rules'] = $request->rulesShrink;
        }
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
            'action' => 'CreateReviewChecklist',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/api/review-rules/checklists',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateReviewChecklistResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建自定义审查清单
     *  *
     * @param CreateReviewChecklistRequest $request CreateReviewChecklistRequest
     *
     * @return CreateReviewChecklistResponse CreateReviewChecklistResponse
     */
    public function createReviewChecklist($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateReviewChecklistHeaders([]);

        return $this->createReviewChecklistWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建签署流程
     *  *
     * @param CreateSignFlowRequest $request CreateSignFlowRequest
     * @param CreateSignFlowHeaders $headers CreateSignFlowHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateSignFlowResponse CreateSignFlowResponse
     */
    public function createSignFlowWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->bizFlowId)) {
            $body['bizFlowId'] = $request->bizFlowId;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
        }
        if (!Utils::isUnset($request->signDocs)) {
            $body['signDocs'] = $request->signDocs;
        }
        if (!Utils::isUnset($request->signFlowConfig)) {
            $body['signFlowConfig'] = $request->signFlowConfig;
        }
        if (!Utils::isUnset($request->signFlowInitiator)) {
            $body['signFlowInitiator'] = $request->signFlowInitiator;
        }
        if (!Utils::isUnset($request->signers)) {
            $body['signers'] = $request->signers;
        }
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
            'action' => 'CreateSignFlow',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/dingEsign/signFlow',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateSignFlowResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建签署流程
     *  *
     * @param CreateSignFlowRequest $request CreateSignFlowRequest
     *
     * @return CreateSignFlowResponse CreateSignFlowResponse
     */
    public function createSignFlow($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateSignFlowHeaders([]);

        return $this->createSignFlowWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 模版合成文件任务创建接口
     *  *
     * @param CreateTemplateProcessTaskRequest $request CreateTemplateProcessTaskRequest
     * @param CreateTemplateProcessTaskHeaders $headers CreateTemplateProcessTaskHeaders
     * @param RuntimeOptions                   $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateTemplateProcessTaskResponse CreateTemplateProcessTaskResponse
     */
    public function createTemplateProcessTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->fillData)) {
            $body['fillData'] = $request->fillData;
        }
        if (!Utils::isUnset($request->formId)) {
            $body['formId'] = $request->formId;
        }
        if (!Utils::isUnset($request->mode)) {
            $body['mode'] = $request->mode;
        }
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
            'action' => 'CreateTemplateProcessTask',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/template/file/createTask',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateTemplateProcessTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 模版合成文件任务创建接口
     *  *
     * @param CreateTemplateProcessTaskRequest $request CreateTemplateProcessTaskRequest
     *
     * @return CreateTemplateProcessTaskResponse CreateTemplateProcessTaskResponse
     */
    public function createTemplateProcessTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateTemplateProcessTaskHeaders([]);

        return $this->createTemplateProcessTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 通过模板发起电子签署流程
     *  *
     * @param CreateTemplateSignFlowRequest $request CreateTemplateSignFlowRequest
     * @param CreateTemplateSignFlowHeaders $headers CreateTemplateSignFlowHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateTemplateSignFlowResponse CreateTemplateSignFlowResponse
     */
    public function createTemplateSignFlowWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->bizFlowId)) {
            $body['bizFlowId'] = $request->bizFlowId;
        }
        if (!Utils::isUnset($request->corpId)) {
            $body['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->fillerAssignments)) {
            $body['fillerAssignments'] = $request->fillerAssignments;
        }
        if (!Utils::isUnset($request->prefillData)) {
            $body['prefillData'] = $request->prefillData;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
        }
        if (!Utils::isUnset($request->signFlowConfig)) {
            $body['signFlowConfig'] = $request->signFlowConfig;
        }
        if (!Utils::isUnset($request->signFlowInitiator)) {
            $body['signFlowInitiator'] = $request->signFlowInitiator;
        }
        if (!Utils::isUnset($request->signerAssignments)) {
            $body['signerAssignments'] = $request->signerAssignments;
        }
        if (!Utils::isUnset($request->templateId)) {
            $body['templateId'] = $request->templateId;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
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
            'action' => 'CreateTemplateSignFlow',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/dingEsign/templateSignFlow',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateTemplateSignFlowResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 通过模板发起电子签署流程
     *  *
     * @param CreateTemplateSignFlowRequest $request CreateTemplateSignFlowRequest
     *
     * @return CreateTemplateSignFlowResponse CreateTemplateSignFlowResponse
     */
    public function createTemplateSignFlow($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateTemplateSignFlowHeaders([]);

        return $this->createTemplateSignFlowWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 删除审查清单里的自定义规则
     *  *
     * @param string                     $ruleId
     * @param string                     $checklistId
     * @param DeleteChecklistRuleRequest $request     DeleteChecklistRuleRequest
     * @param DeleteChecklistRuleHeaders $headers     DeleteChecklistRuleHeaders
     * @param RuntimeOptions             $runtime     runtime options for this request RuntimeOptions
     *
     * @return DeleteChecklistRuleResponse DeleteChecklistRuleResponse
     */
    public function deleteChecklistRuleWithOptions($ruleId, $checklistId, $request, $headers, $runtime)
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
            'action' => 'DeleteChecklistRule',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/api/review-rules/checklists/' . $checklistId . '/rules/' . $ruleId . '',
            'method' => 'DELETE',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DeleteChecklistRuleResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除审查清单里的自定义规则
     *  *
     * @param string                     $ruleId
     * @param string                     $checklistId
     * @param DeleteChecklistRuleRequest $request     DeleteChecklistRuleRequest
     *
     * @return DeleteChecklistRuleResponse DeleteChecklistRuleResponse
     */
    public function deleteChecklistRule($ruleId, $checklistId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteChecklistRuleHeaders([]);

        return $this->deleteChecklistRuleWithOptions($ruleId, $checklistId, $request, $headers, $runtime);
    }

    /**
     * @summary 删除自定义审查清单
     *  *
     * @param string                       $checklistId
     * @param DeleteReviewChecklistRequest $request     DeleteReviewChecklistRequest
     * @param DeleteReviewChecklistHeaders $headers     DeleteReviewChecklistHeaders
     * @param RuntimeOptions               $runtime     runtime options for this request RuntimeOptions
     *
     * @return DeleteReviewChecklistResponse DeleteReviewChecklistResponse
     */
    public function deleteReviewChecklistWithOptions($checklistId, $request, $headers, $runtime)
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
            'action' => 'DeleteReviewChecklist',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/api/review-rules/checklists/' . $checklistId . '',
            'method' => 'DELETE',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DeleteReviewChecklistResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除自定义审查清单
     *  *
     * @param string                       $checklistId
     * @param DeleteReviewChecklistRequest $request     DeleteReviewChecklistRequest
     *
     * @return DeleteReviewChecklistResponse DeleteReviewChecklistResponse
     */
    public function deleteReviewChecklist($checklistId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteReviewChecklistHeaders([]);

        return $this->deleteReviewChecklistWithOptions($checklistId, $request, $headers, $runtime);
    }

    /**
     * @summary 天谷侧查询审批单
     *  *
     * @param EsignQueryApprovalInfoRequest $request EsignQueryApprovalInfoRequest
     * @param EsignQueryApprovalInfoHeaders $headers EsignQueryApprovalInfoHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return EsignQueryApprovalInfoResponse EsignQueryApprovalInfoResponse
     */
    public function esignQueryApprovalInfoWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->corpId)) {
            $body['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->esignFlowId)) {
            $body['esignFlowId'] = $request->esignFlowId;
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
            'action' => 'EsignQueryApprovalInfo',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/esign/approvalInfos/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return EsignQueryApprovalInfoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 天谷侧查询审批单
     *  *
     * @param EsignQueryApprovalInfoRequest $request EsignQueryApprovalInfoRequest
     *
     * @return EsignQueryApprovalInfoResponse EsignQueryApprovalInfoResponse
     */
    public function esignQueryApprovalInfo($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new EsignQueryApprovalInfoHeaders([]);

        return $this->esignQueryApprovalInfoWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 天谷侧查询授权信息接口
     *  *
     * @param EsignQueryGrantInfoRequest $request EsignQueryGrantInfoRequest
     * @param EsignQueryGrantInfoHeaders $headers EsignQueryGrantInfoHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return EsignQueryGrantInfoResponse EsignQueryGrantInfoResponse
     */
    public function esignQueryGrantInfoWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->corpId)) {
            $body['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->extension)) {
            $body['extension'] = $request->extension;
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
            'action' => 'EsignQueryGrantInfo',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/esign/anthInfos/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return EsignQueryGrantInfoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 天谷侧查询授权信息接口
     *  *
     * @param EsignQueryGrantInfoRequest $request EsignQueryGrantInfoRequest
     *
     * @return EsignQueryGrantInfoResponse EsignQueryGrantInfoResponse
     */
    public function esignQueryGrantInfo($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new EsignQueryGrantInfoHeaders([]);

        return $this->esignQueryGrantInfoWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 天谷侧查询获取免登信息
     *  *
     * @param EsignQueryIdentityByTicketRequest $request EsignQueryIdentityByTicketRequest
     * @param EsignQueryIdentityByTicketHeaders $headers EsignQueryIdentityByTicketHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return EsignQueryIdentityByTicketResponse EsignQueryIdentityByTicketResponse
     */
    public function esignQueryIdentityByTicketWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->corpId)) {
            $body['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->extension)) {
            $body['extension'] = $request->extension;
        }
        if (!Utils::isUnset($request->ticket)) {
            $body['ticket'] = $request->ticket;
        }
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
            'action' => 'EsignQueryIdentityByTicket',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/esign/tickets/identities/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return EsignQueryIdentityByTicketResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 天谷侧查询获取免登信息
     *  *
     * @param EsignQueryIdentityByTicketRequest $request EsignQueryIdentityByTicketRequest
     *
     * @return EsignQueryIdentityByTicketResponse EsignQueryIdentityByTicketResponse
     */
    public function esignQueryIdentityByTicket($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new EsignQueryIdentityByTicketHeaders([]);

        return $this->esignQueryIdentityByTicketWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary e签宝电子签事件同步回传接口
     *  *
     * @param EsignSyncEventRequest $request EsignSyncEventRequest
     * @param EsignSyncEventHeaders $headers EsignSyncEventHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return EsignSyncEventResponse EsignSyncEventResponse
     */
    public function esignSyncEventWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->action)) {
            $body['action'] = $request->action;
        }
        if (!Utils::isUnset($request->corpId)) {
            $body['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->esignData)) {
            $body['esignData'] = $request->esignData;
        }
        if (!Utils::isUnset($request->extension)) {
            $body['extension'] = $request->extension;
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
            'action' => 'EsignSyncEvent',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/esign/events/sync',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return EsignSyncEventResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary e签宝电子签事件同步回传接口
     *  *
     * @param EsignSyncEventRequest $request EsignSyncEventRequest
     *
     * @return EsignSyncEventResponse EsignSyncEventResponse
     */
    public function esignSyncEvent($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new EsignSyncEventHeaders([]);

        return $this->esignSyncEventWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 校验钉钉用户能否访问e签宝页面接口
     *  *
     * @param EsignUserVerifyRequest $request EsignUserVerifyRequest
     * @param EsignUserVerifyHeaders $headers EsignUserVerifyHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return EsignUserVerifyResponse EsignUserVerifyResponse
     */
    public function esignUserVerifyWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->corpId)) {
            $body['corpId'] = $request->corpId;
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
            'action' => 'EsignUserVerify',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/esign/user/verify',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return EsignUserVerifyResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 校验钉钉用户能否访问e签宝页面接口
     *  *
     * @param EsignUserVerifyRequest $request EsignUserVerifyRequest
     *
     * @return EsignUserVerifyResponse EsignUserVerifyResponse
     */
    public function esignUserVerify($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new EsignUserVerifyHeaders([]);

        return $this->esignUserVerifyWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 完成工单审查接口
     *  *
     * @param FinishReviewOrderRequest $request FinishReviewOrderRequest
     * @param FinishReviewOrderHeaders $headers FinishReviewOrderHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return FinishReviewOrderResponse FinishReviewOrderResponse
     */
    public function finishReviewOrderWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->endFiles)) {
            $body['endFiles'] = $request->endFiles;
        }
        if (!Utils::isUnset($request->extension)) {
            $body['extension'] = $request->extension;
        }
        if (!Utils::isUnset($request->orderId)) {
            $body['orderId'] = $request->orderId;
        }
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
            'action' => 'FinishReviewOrder',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/reviews/finish',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return FinishReviewOrderResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 完成工单审查接口
     *  *
     * @param FinishReviewOrderRequest $request FinishReviewOrderRequest
     *
     * @return FinishReviewOrderResponse FinishReviewOrderResponse
     */
    public function finishReviewOrder($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new FinishReviewOrderHeaders([]);

        return $this->finishReviewOrderWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 异步发起合同解析结果
     *  *
     * @param GetAsyncCreateContractAnalysisRequest $request GetAsyncCreateContractAnalysisRequest
     * @param GetAsyncCreateContractAnalysisHeaders $headers GetAsyncCreateContractAnalysisHeaders
     * @param RuntimeOptions                        $runtime runtime options for this request RuntimeOptions
     *
     * @return GetAsyncCreateContractAnalysisResponse GetAsyncCreateContractAnalysisResponse
     */
    public function getAsyncCreateContractAnalysisWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->fileInfo)) {
            $body['fileInfo'] = $request->fileInfo;
        }
        if (!Utils::isUnset($request->originatorUserId)) {
            $body['originatorUserId'] = $request->originatorUserId;
        }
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
            'action' => 'GetAsyncCreateContractAnalysis',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/review/getAsyncContractAnalysisResult',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetAsyncCreateContractAnalysisResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 异步发起合同解析结果
     *  *
     * @param GetAsyncCreateContractAnalysisRequest $request GetAsyncCreateContractAnalysisRequest
     *
     * @return GetAsyncCreateContractAnalysisResponse GetAsyncCreateContractAnalysisResponse
     */
    public function getAsyncCreateContractAnalysis($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetAsyncCreateContractAnalysisHeaders([]);

        return $this->getAsyncCreateContractAnalysisWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取合同解析结果
     *  *
     * @param GetContractAnalysisResultRequest $request GetContractAnalysisResultRequest
     * @param GetContractAnalysisResultHeaders $headers GetContractAnalysisResultHeaders
     * @param RuntimeOptions                   $runtime runtime options for this request RuntimeOptions
     *
     * @return GetContractAnalysisResultResponse GetContractAnalysisResultResponse
     */
    public function getContractAnalysisResultWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->fileInfo)) {
            $body['fileInfo'] = $request->fileInfo;
        }
        if (!Utils::isUnset($request->originatorUserId)) {
            $body['originatorUserId'] = $request->originatorUserId;
        }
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
            'action' => 'GetContractAnalysisResult',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/review/getContractAnalysisResult',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetContractAnalysisResultResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取合同解析结果
     *  *
     * @param GetContractAnalysisResultRequest $request GetContractAnalysisResultRequest
     *
     * @return GetContractAnalysisResultResponse GetContractAnalysisResultResponse
     */
    public function getContractAnalysisResult($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetContractAnalysisResultHeaders([]);

        return $this->getContractAnalysisResultWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 智能法务查询合同审查权益
     *  *
     * @param GetContractReviewBenefitRequest $request GetContractReviewBenefitRequest
     * @param GetContractReviewBenefitHeaders $headers GetContractReviewBenefitHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return GetContractReviewBenefitResponse GetContractReviewBenefitResponse
     */
    public function getContractReviewBenefitWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->reviewType)) {
            $body['reviewType'] = $request->reviewType;
        }
        if (!Utils::isUnset($request->taskId)) {
            $body['taskId'] = $request->taskId;
        }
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
            'action' => 'GetContractReviewBenefit',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/review/getBenefit',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetContractReviewBenefitResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 智能法务查询合同审查权益
     *  *
     * @param GetContractReviewBenefitRequest $request GetContractReviewBenefitRequest
     *
     * @return GetContractReviewBenefitResponse GetContractReviewBenefitResponse
     */
    public function getContractReviewBenefit($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetContractReviewBenefitHeaders([]);

        return $this->getContractReviewBenefitWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 智能法务查询合同审查结果
     *  *
     * @param GetContractReviewResultRequest $tmpReq  GetContractReviewResultRequest
     * @param GetContractReviewResultHeaders $headers GetContractReviewResultHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return GetContractReviewResultResponse GetContractReviewResultResponse
     */
    public function getContractReviewResultWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new GetContractReviewResultShrinkRequest([]);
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
            'action' => 'GetContractReviewResult',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/review/getResult',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetContractReviewResultResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 智能法务查询合同审查结果
     *  *
     * @param GetContractReviewResultRequest $request GetContractReviewResultRequest
     *
     * @return GetContractReviewResultResponse GetContractReviewResultResponse
     */
    public function getContractReviewResult($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetContractReviewResultHeaders([]);

        return $this->getContractReviewResultWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取合同的审查结果
     *  *
     * @param GetContractReviewResultsRequest $request GetContractReviewResultsRequest
     * @param GetContractReviewResultsHeaders $headers GetContractReviewResultsHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return GetContractReviewResultsResponse GetContractReviewResultsResponse
     */
    public function getContractReviewResultsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->reviewId)) {
            $query['review_id'] = $request->reviewId;
        }
        if (!Utils::isUnset($request->sessionId)) {
            $query['session_id'] = $request->sessionId;
        }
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
            'action' => 'GetContractReviewResults',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/api/review/result',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetContractReviewResultsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取合同的审查结果
     *  *
     * @param GetContractReviewResultsRequest $request GetContractReviewResultsRequest
     *
     * @return GetContractReviewResultsResponse GetContractReviewResultsResponse
     */
    public function getContractReviewResults($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetContractReviewResultsHeaders([]);

        return $this->getContractReviewResultsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取合同的审查状态
     *  *
     * @param GetContractReviewStatusRequest $request GetContractReviewStatusRequest
     * @param GetContractReviewStatusHeaders $headers GetContractReviewStatusHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return GetContractReviewStatusResponse GetContractReviewStatusResponse
     */
    public function getContractReviewStatusWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->reviewId)) {
            $query['review_id'] = $request->reviewId;
        }
        if (!Utils::isUnset($request->sessionId)) {
            $query['session_id'] = $request->sessionId;
        }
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
            'action' => 'GetContractReviewStatus',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/api/review/status',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetContractReviewStatusResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取合同的审查状态
     *  *
     * @param GetContractReviewStatusRequest $request GetContractReviewStatusRequest
     *
     * @return GetContractReviewStatusResponse GetContractReviewStatusResponse
     */
    public function getContractReviewStatus($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetContractReviewStatusHeaders([]);

        return $this->getContractReviewStatusWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取合同主体风险结果
     *  *
     * @param GetContractSubjectRiskResultRequest $request GetContractSubjectRiskResultRequest
     * @param GetContractSubjectRiskResultHeaders $headers GetContractSubjectRiskResultHeaders
     * @param RuntimeOptions                      $runtime runtime options for this request RuntimeOptions
     *
     * @return GetContractSubjectRiskResultResponse GetContractSubjectRiskResultResponse
     */
    public function getContractSubjectRiskResultWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->reviewType)) {
            $body['reviewType'] = $request->reviewType;
        }
        if (!Utils::isUnset($request->taskId)) {
            $body['taskId'] = $request->taskId;
        }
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
            'action' => 'GetContractSubjectRiskResult',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/review/getSubjectRiskResult',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetContractSubjectRiskResultResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取合同主体风险结果
     *  *
     * @param GetContractSubjectRiskResultRequest $request GetContractSubjectRiskResultRequest
     *
     * @return GetContractSubjectRiskResultResponse GetContractSubjectRiskResultResponse
     */
    public function getContractSubjectRiskResult($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetContractSubjectRiskResultHeaders([]);

        return $this->getContractSubjectRiskResultWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取流程文件下载地址
     *  *
     * @param GetFileDownloadUrlRequest $request GetFileDownloadUrlRequest
     * @param GetFileDownloadUrlHeaders $headers GetFileDownloadUrlHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return GetFileDownloadUrlResponse GetFileDownloadUrlResponse
     */
    public function getFileDownloadUrlWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->bizFlowId)) {
            $body['bizFlowId'] = $request->bizFlowId;
        }
        if (!Utils::isUnset($request->fileId)) {
            $body['fileId'] = $request->fileId;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
        }
        if (!Utils::isUnset($request->signFlowId)) {
            $body['signFlowId'] = $request->signFlowId;
        }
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
            'action' => 'GetFileDownloadUrl',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/dingEsign/signFlow/files/downloadUrls',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetFileDownloadUrlResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取流程文件下载地址
     *  *
     * @param GetFileDownloadUrlRequest $request GetFileDownloadUrlRequest
     *
     * @return GetFileDownloadUrlResponse GetFileDownloadUrlResponse
     */
    public function getFileDownloadUrl($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetFileDownloadUrlHeaders([]);

        return $this->getFileDownloadUrlWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取自定义审查清单
     *  *
     * @param string                    $checklistId
     * @param GetReviewChecklistRequest $request     GetReviewChecklistRequest
     * @param GetReviewChecklistHeaders $headers     GetReviewChecklistHeaders
     * @param RuntimeOptions            $runtime     runtime options for this request RuntimeOptions
     *
     * @return GetReviewChecklistResponse GetReviewChecklistResponse
     */
    public function getReviewChecklistWithOptions($checklistId, $request, $headers, $runtime)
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
            'action' => 'GetReviewChecklist',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/api/review-rules/checklists/' . $checklistId . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetReviewChecklistResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取自定义审查清单
     *  *
     * @param string                    $checklistId
     * @param GetReviewChecklistRequest $request     GetReviewChecklistRequest
     *
     * @return GetReviewChecklistResponse GetReviewChecklistResponse
     */
    public function getReviewChecklist($checklistId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetReviewChecklistHeaders([]);

        return $this->getReviewChecklistWithOptions($checklistId, $request, $headers, $runtime);
    }

    /**
     * @summary 列出企业审查清单
     *  *
     * @param ListReviewChecklistsRequest $request ListReviewChecklistsRequest
     * @param ListReviewChecklistsHeaders $headers ListReviewChecklistsHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return ListReviewChecklistsResponse ListReviewChecklistsResponse
     */
    public function listReviewChecklistsWithOptions($request, $headers, $runtime)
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
            'action' => 'ListReviewChecklists',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/api/review-rules/checklists',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListReviewChecklistsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 列出企业审查清单
     *  *
     * @param ListReviewChecklistsRequest $request ListReviewChecklistsRequest
     *
     * @return ListReviewChecklistsResponse ListReviewChecklistsResponse
     */
    public function listReviewChecklists($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListReviewChecklistsHeaders([]);

        return $this->listReviewChecklistsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 开通电子签免费试用
     *  *
     * @param OpenEsignFreeTrailRequest $request OpenEsignFreeTrailRequest
     * @param OpenEsignFreeTrailHeaders $headers OpenEsignFreeTrailHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return OpenEsignFreeTrailResponse OpenEsignFreeTrailResponse
     */
    public function openEsignFreeTrailWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->corpId)) {
            $body['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->extension)) {
            $body['extension'] = $request->extension;
        }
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
            'action' => 'OpenEsignFreeTrail',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/openEsignFreeTrail',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return OpenEsignFreeTrailResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 开通电子签免费试用
     *  *
     * @param OpenEsignFreeTrailRequest $request OpenEsignFreeTrailRequest
     *
     * @return OpenEsignFreeTrailResponse OpenEsignFreeTrailResponse
     */
    public function openEsignFreeTrail($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new OpenEsignFreeTrailHeaders([]);

        return $this->openEsignFreeTrailWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary e签宝查询智能合同版本接口
     *  *
     * @param QueryAdvancedContractVersionRequest $request QueryAdvancedContractVersionRequest
     * @param QueryAdvancedContractVersionHeaders $headers QueryAdvancedContractVersionHeaders
     * @param RuntimeOptions                      $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryAdvancedContractVersionResponse QueryAdvancedContractVersionResponse
     */
    public function queryAdvancedContractVersionWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->corpId)) {
            $body['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->extension)) {
            $body['extension'] = $request->extension;
        }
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
            'action' => 'QueryAdvancedContractVersion',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/versions/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryAdvancedContractVersionResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary e签宝查询智能合同版本接口
     *  *
     * @param QueryAdvancedContractVersionRequest $request QueryAdvancedContractVersionRequest
     *
     * @return QueryAdvancedContractVersionResponse QueryAdvancedContractVersionResponse
     */
    public function queryAdvancedContractVersion($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryAdvancedContractVersionHeaders([]);

        return $this->queryAdvancedContractVersionWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询合同比对结果
     *  *
     * @param QueryContractAppsCompareResultRequest $request QueryContractAppsCompareResultRequest
     * @param QueryContractAppsCompareResultHeaders $headers QueryContractAppsCompareResultHeaders
     * @param RuntimeOptions                        $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryContractAppsCompareResultResponse QueryContractAppsCompareResultResponse
     */
    public function queryContractAppsCompareResultWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->compareTaskId)) {
            $body['compareTaskId'] = $request->compareTaskId;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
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
            'action' => 'QueryContractAppsCompareResult',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/apps/comparisonResults/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryContractAppsCompareResultResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询合同比对结果
     *  *
     * @param QueryContractAppsCompareResultRequest $request QueryContractAppsCompareResultRequest
     *
     * @return QueryContractAppsCompareResultResponse QueryContractAppsCompareResultResponse
     */
    public function queryContractAppsCompareResult($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryContractAppsCompareResultHeaders([]);

        return $this->queryContractAppsCompareResultWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询合同提取结果
     *  *
     * @param QueryContractAppsExtractResultRequest $request QueryContractAppsExtractResultRequest
     * @param QueryContractAppsExtractResultHeaders $headers QueryContractAppsExtractResultHeaders
     * @param RuntimeOptions                        $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryContractAppsExtractResultResponse QueryContractAppsExtractResultResponse
     */
    public function queryContractAppsExtractResultWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->extractTaskId)) {
            $body['extractTaskId'] = $request->extractTaskId;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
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
            'action' => 'QueryContractAppsExtractResult',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/apps/extractResults/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryContractAppsExtractResultResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询合同提取结果
     *  *
     * @param QueryContractAppsExtractResultRequest $request QueryContractAppsExtractResultRequest
     *
     * @return QueryContractAppsExtractResultResponse QueryContractAppsExtractResultResponse
     */
    public function queryContractAppsExtractResult($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryContractAppsExtractResultHeaders([]);

        return $this->queryContractAppsExtractResultWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询合同审查结果
     *  *
     * @param QueryContractAppsReviewResultRequest $request QueryContractAppsReviewResultRequest
     * @param QueryContractAppsReviewResultHeaders $headers QueryContractAppsReviewResultHeaders
     * @param RuntimeOptions                       $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryContractAppsReviewResultResponse QueryContractAppsReviewResultResponse
     */
    public function queryContractAppsReviewResultWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
        }
        if (!Utils::isUnset($request->reviewTaskId)) {
            $body['reviewTaskId'] = $request->reviewTaskId;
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
            'action' => 'QueryContractAppsReviewResult',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/apps/reviewResults/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryContractAppsReviewResultResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询合同审查结果
     *  *
     * @param QueryContractAppsReviewResultRequest $request QueryContractAppsReviewResultRequest
     *
     * @return QueryContractAppsReviewResultResponse QueryContractAppsReviewResultResponse
     */
    public function queryContractAppsReviewResult($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryContractAppsReviewResultHeaders([]);

        return $this->queryContractAppsReviewResultWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询合同条款抽取结果
     *  *
     * @param QueryContractAppsTermsExtractResultRequest $request QueryContractAppsTermsExtractResultRequest
     * @param QueryContractAppsTermsExtractResultHeaders $headers QueryContractAppsTermsExtractResultHeaders
     * @param RuntimeOptions                             $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryContractAppsTermsExtractResultResponse QueryContractAppsTermsExtractResultResponse
     */
    public function queryContractAppsTermsExtractResultWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->extractTaskId)) {
            $body['extractTaskId'] = $request->extractTaskId;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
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
            'action' => 'QueryContractAppsTermsExtractResult',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/apps/termsExtractResults/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryContractAppsTermsExtractResultResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询合同条款抽取结果
     *  *
     * @param QueryContractAppsTermsExtractResultRequest $request QueryContractAppsTermsExtractResultRequest
     *
     * @return QueryContractAppsTermsExtractResultResponse QueryContractAppsTermsExtractResultResponse
     */
    public function queryContractAppsTermsExtractResult($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryContractAppsTermsExtractResultHeaders([]);

        return $this->queryContractAppsTermsExtractResultWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询合同比对任务列表
     *  *
     * @param QueryContractCompareListRequest $request QueryContractCompareListRequest
     * @param QueryContractCompareListHeaders $headers QueryContractCompareListHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryContractCompareListResponse QueryContractCompareListResponse
     */
    public function queryContractCompareListWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->endTime)) {
            $body['endTime'] = $request->endTime;
        }
        if (!Utils::isUnset($request->pageNum)) {
            $body['pageNum'] = $request->pageNum;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $body['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
        }
        if (!Utils::isUnset($request->startTime)) {
            $body['startTime'] = $request->startTime;
        }
        if (!Utils::isUnset($request->status)) {
            $body['status'] = $request->status;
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
            'action' => 'QueryContractCompareList',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/comparisonResults/queryList',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryContractCompareListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询合同比对任务列表
     *  *
     * @param QueryContractCompareListRequest $request QueryContractCompareListRequest
     *
     * @return QueryContractCompareListResponse QueryContractCompareListResponse
     */
    public function queryContractCompareList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryContractCompareListHeaders([]);

        return $this->queryContractCompareListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询合同比对结果
     *  *
     * @param QueryContractCompareResultRequest $request QueryContractCompareResultRequest
     * @param QueryContractCompareResultHeaders $headers QueryContractCompareResultHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryContractCompareResultResponse QueryContractCompareResultResponse
     */
    public function queryContractCompareResultWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->compareTaskId)) {
            $body['compareTaskId'] = $request->compareTaskId;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
        }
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
            'action' => 'QueryContractCompareResult',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/comparisonResults/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryContractCompareResultResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询合同比对结果
     *  *
     * @param QueryContractCompareResultRequest $request QueryContractCompareResultRequest
     *
     * @return QueryContractCompareResultResponse QueryContractCompareResultResponse
     */
    public function queryContractCompareResult($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryContractCompareResultHeaders([]);

        return $this->queryContractCompareResultWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询合同提取结果
     *  *
     * @param QueryContractExtractResultRequest $request QueryContractExtractResultRequest
     * @param QueryContractExtractResultHeaders $headers QueryContractExtractResultHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryContractExtractResultResponse QueryContractExtractResultResponse
     */
    public function queryContractExtractResultWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->extractTaskId)) {
            $body['extractTaskId'] = $request->extractTaskId;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
        }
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
            'action' => 'QueryContractExtractResult',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/extractResults/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryContractExtractResultResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询合同提取结果
     *  *
     * @param QueryContractExtractResultRequest $request QueryContractExtractResultRequest
     *
     * @return QueryContractExtractResultResponse QueryContractExtractResultResponse
     */
    public function queryContractExtractResult($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryContractExtractResultHeaders([]);

        return $this->queryContractExtractResultWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询合同审查结果
     *  *
     * @param QueryContractReviewResultRequest $request QueryContractReviewResultRequest
     * @param QueryContractReviewResultHeaders $headers QueryContractReviewResultHeaders
     * @param RuntimeOptions                   $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryContractReviewResultResponse QueryContractReviewResultResponse
     */
    public function queryContractReviewResultWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
        }
        if (!Utils::isUnset($request->reviewTaskId)) {
            $body['reviewTaskId'] = $request->reviewTaskId;
        }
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
            'action' => 'QueryContractReviewResult',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/reviewResults/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryContractReviewResultResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询合同审查结果
     *  *
     * @param QueryContractReviewResultRequest $request QueryContractReviewResultRequest
     *
     * @return QueryContractReviewResultResponse QueryContractReviewResultResponse
     */
    public function queryContractReviewResult($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryContractReviewResultHeaders([]);

        return $this->queryContractReviewResultWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询合同电子签相关信息
     *  *
     * @param QueryContractSignInfoRequest $request QueryContractSignInfoRequest
     * @param QueryContractSignInfoHeaders $headers QueryContractSignInfoHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryContractSignInfoResponse QueryContractSignInfoResponse
     */
    public function queryContractSignInfoWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->contractBizId)) {
            $query['contractBizId'] = $request->contractBizId;
        }
        if (!Utils::isUnset($request->corpId)) {
            $query['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->staffId)) {
            $query['staffId'] = $request->staffId;
        }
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
            'action' => 'QueryContractSignInfo',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/queryContractSignInfo',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryContractSignInfoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询合同电子签相关信息
     *  *
     * @param QueryContractSignInfoRequest $request QueryContractSignInfoRequest
     *
     * @return QueryContractSignInfoResponse QueryContractSignInfoResponse
     */
    public function queryContractSignInfo($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryContractSignInfoHeaders([]);

        return $this->queryContractSignInfoWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询文件合成结果
     *  *
     * @param QueryFileProcessResultRequest $request QueryFileProcessResultRequest
     * @param QueryFileProcessResultHeaders $headers QueryFileProcessResultHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryFileProcessResultResponse QueryFileProcessResultResponse
     */
    public function queryFileProcessResultWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->renderTaskId)) {
            $body['renderTaskId'] = $request->renderTaskId;
        }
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
            'action' => 'QueryFileProcessResult',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/template/file/queryResult',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryFileProcessResultResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询文件合成结果
     *  *
     * @param QueryFileProcessResultRequest $request QueryFileProcessResultRequest
     *
     * @return QueryFileProcessResultResponse QueryFileProcessResultResponse
     */
    public function queryFileProcessResult($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryFileProcessResultHeaders([]);

        return $this->queryFileProcessResultWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询签署流程详情
     *  *
     * @param QuerySignFlowDetailRequest $request QuerySignFlowDetailRequest
     * @param QuerySignFlowDetailHeaders $headers QuerySignFlowDetailHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return QuerySignFlowDetailResponse QuerySignFlowDetailResponse
     */
    public function querySignFlowDetailWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->bizFlowId)) {
            $body['bizFlowId'] = $request->bizFlowId;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
        }
        if (!Utils::isUnset($request->signFlowId)) {
            $body['signFlowId'] = $request->signFlowId;
        }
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
            'action' => 'QuerySignFlowDetail',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/dingEsign/signFlow/detail',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QuerySignFlowDetailResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询签署流程详情
     *  *
     * @param QuerySignFlowDetailRequest $request QuerySignFlowDetailRequest
     *
     * @return QuerySignFlowDetailResponse QuerySignFlowDetailResponse
     */
    public function querySignFlowDetail($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QuerySignFlowDetailHeaders([]);

        return $this->querySignFlowDetailWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询签署任务
     *  *
     * @param QuerySignTaskRequest $request QuerySignTaskRequest
     * @param QuerySignTaskHeaders $headers QuerySignTaskHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return QuerySignTaskResponse QuerySignTaskResponse
     */
    public function querySignTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->bizFlowId)) {
            $body['bizFlowId'] = $request->bizFlowId;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
        }
        if (!Utils::isUnset($request->signFlowId)) {
            $body['signFlowId'] = $request->signFlowId;
        }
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
            'action' => 'QuerySignTask',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/dingEsign/signTask/detail',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QuerySignTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询签署任务
     *  *
     * @param QuerySignTaskRequest $request QuerySignTaskRequest
     *
     * @return QuerySignTaskResponse QuerySignTaskResponse
     */
    public function querySignTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QuerySignTaskHeaders([]);

        return $this->querySignTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 相对方企业风险查询
     *  *
     * @param QuerySubjectPublicRiskRequest $request QuerySubjectPublicRiskRequest
     * @param string[]                      $headers map
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return QuerySubjectPublicRiskResponse QuerySubjectPublicRiskResponse
     */
    public function querySubjectPublicRiskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->bizId)) {
            $query['bizId'] = $request->bizId;
        }
        if (!Utils::isUnset($request->companyId)) {
            $query['companyId'] = $request->companyId;
        }
        if (!Utils::isUnset($request->contractAmount)) {
            $query['contractAmount'] = $request->contractAmount;
        }
        if (!Utils::isUnset($request->contractType)) {
            $query['contractType'] = $request->contractType;
        }
        if (!Utils::isUnset($request->corpId)) {
            $query['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->creditCode)) {
            $query['creditCode'] = $request->creditCode;
        }
        if (!Utils::isUnset($request->from)) {
            $query['from'] = $request->from;
        }
        if (!Utils::isUnset($request->registrationNumber)) {
            $query['registrationNumber'] = $request->registrationNumber;
        }
        if (!Utils::isUnset($request->staffId)) {
            $query['staffId'] = $request->staffId;
        }
        if (!Utils::isUnset($request->subjectName)) {
            $query['subjectName'] = $request->subjectName;
        }
        $req = new OpenApiRequest([
            'headers' => $headers,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QuerySubjectPublicRisk',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/subjects/risks/query',
            'method' => 'POST',
            'authType' => 'Anonymous',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QuerySubjectPublicRiskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 相对方企业风险查询
     *  *
     * @param QuerySubjectPublicRiskRequest $request QuerySubjectPublicRiskRequest
     *
     * @return QuerySubjectPublicRiskResponse QuerySubjectPublicRiskResponse
     */
    public function querySubjectPublicRisk($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = [];

        return $this->querySubjectPublicRiskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询电子签模板详情
     *  *
     * @param QueryTemplateDetailRequest $request QueryTemplateDetailRequest
     * @param QueryTemplateDetailHeaders $headers QueryTemplateDetailHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryTemplateDetailResponse QueryTemplateDetailResponse
     */
    public function queryTemplateDetailWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->corpId)) {
            $body['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
        }
        if (!Utils::isUnset($request->templateId)) {
            $body['templateId'] = $request->templateId;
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
            'action' => 'QueryTemplateDetail',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/dingEsign/templates/detail',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryTemplateDetailResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询电子签模板详情
     *  *
     * @param QueryTemplateDetailRequest $request QueryTemplateDetailRequest
     *
     * @return QueryTemplateDetailResponse QueryTemplateDetailResponse
     */
    public function queryTemplateDetail($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryTemplateDetailHeaders([]);

        return $this->queryTemplateDetailWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询电子签模板列表
     *  *
     * @param QueryTemplatesRequest $request QueryTemplatesRequest
     * @param QueryTemplatesHeaders $headers QueryTemplatesHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryTemplatesResponse QueryTemplatesResponse
     */
    public function queryTemplatesWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->companyId)) {
            $body['companyId'] = $request->companyId;
        }
        if (!Utils::isUnset($request->companyName)) {
            $body['companyName'] = $request->companyName;
        }
        if (!Utils::isUnset($request->corpId)) {
            $body['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->pageNumber)) {
            $body['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $body['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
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
            'action' => 'QueryTemplates',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/dingEsign/templates/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryTemplatesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询电子签模板列表
     *  *
     * @param QueryTemplatesRequest $request QueryTemplatesRequest
     *
     * @return QueryTemplatesResponse QueryTemplatesResponse
     */
    public function queryTemplates($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryTemplatesHeaders([]);

        return $this->queryTemplatesWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询文件关键字位置
     *  *
     * @param SearchFileKeywordPositionsRequest $request SearchFileKeywordPositionsRequest
     * @param SearchFileKeywordPositionsHeaders $headers SearchFileKeywordPositionsHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return SearchFileKeywordPositionsResponse SearchFileKeywordPositionsResponse
     */
    public function searchFileKeywordPositionsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->fileId)) {
            $body['fileId'] = $request->fileId;
        }
        if (!Utils::isUnset($request->fileName)) {
            $body['fileName'] = $request->fileName;
        }
        if (!Utils::isUnset($request->fileSize)) {
            $body['fileSize'] = $request->fileSize;
        }
        if (!Utils::isUnset($request->fileType)) {
            $body['fileType'] = $request->fileType;
        }
        if (!Utils::isUnset($request->keyword)) {
            $body['keyword'] = $request->keyword;
        }
        if (!Utils::isUnset($request->requestId)) {
            $body['requestId'] = $request->requestId;
        }
        if (!Utils::isUnset($request->spaceId)) {
            $body['spaceId'] = $request->spaceId;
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
            'action' => 'SearchFileKeywordPositions',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/dingEsign/files/keywordPositions',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SearchFileKeywordPositionsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询文件关键字位置
     *  *
     * @param SearchFileKeywordPositionsRequest $request SearchFileKeywordPositionsRequest
     *
     * @return SearchFileKeywordPositionsResponse SearchFileKeywordPositionsResponse
     */
    public function searchFileKeywordPositions($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SearchFileKeywordPositionsHeaders([]);

        return $this->searchFileKeywordPositionsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 发送合同相关卡片
     *  *
     * @param SendContractCardRequest $request SendContractCardRequest
     * @param SendContractCardHeaders $headers SendContractCardHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return SendContractCardResponse SendContractCardResponse
     */
    public function sendContractCardWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->cardType)) {
            $body['cardType'] = $request->cardType;
        }
        if (!Utils::isUnset($request->contractInfo)) {
            $body['contractInfo'] = $request->contractInfo;
        }
        if (!Utils::isUnset($request->corpId)) {
            $body['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->extension)) {
            $body['extension'] = $request->extension;
        }
        if (!Utils::isUnset($request->processInstanceId)) {
            $body['processInstanceId'] = $request->processInstanceId;
        }
        if (!Utils::isUnset($request->receiveGroups)) {
            $body['receiveGroups'] = $request->receiveGroups;
        }
        if (!Utils::isUnset($request->receivers)) {
            $body['receivers'] = $request->receivers;
        }
        if (!Utils::isUnset($request->sender)) {
            $body['sender'] = $request->sender;
        }
        if (!Utils::isUnset($request->syncSingleChat)) {
            $body['syncSingleChat'] = $request->syncSingleChat;
        }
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
            'action' => 'SendContractCard',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/cards/send',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SendContractCardResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 发送合同相关卡片
     *  *
     * @param SendContractCardRequest $request SendContractCardRequest
     *
     * @return SendContractCardResponse SendContractCardResponse
     */
    public function sendContractCard($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SendContractCardHeaders([]);

        return $this->sendContractCardWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 同步签署事件
     *  *
     * @param SyncSignEventRequest $tmpReq  SyncSignEventRequest
     * @param SyncSignEventHeaders $headers SyncSignEventHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return SyncSignEventResponse SyncSignEventResponse
     */
    public function syncSignEventWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new SyncSignEventShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->extInfo)) {
            $request->extInfoShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->extInfo, 'extInfo', 'json');
        }
        if (!Utils::isUnset($tmpReq->sealType)) {
            $request->sealTypeShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->sealType, 'sealType', 'json');
        }
        if (!Utils::isUnset($tmpReq->signFileList)) {
            $request->signFileListShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->signFileList, 'signFileList', 'json');
        }
        $query = [];
        if (!Utils::isUnset($request->contractBizId)) {
            $query['contractBizId'] = $request->contractBizId;
        }
        if (!Utils::isUnset($request->corpId)) {
            $query['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->extInfoShrink)) {
            $query['extInfo'] = $request->extInfoShrink;
        }
        if (!Utils::isUnset($request->sealTypeShrink)) {
            $query['sealType'] = $request->sealTypeShrink;
        }
        if (!Utils::isUnset($request->signDate)) {
            $query['signDate'] = $request->signDate;
        }
        if (!Utils::isUnset($request->signFileListShrink)) {
            $query['signFileList'] = $request->signFileListShrink;
        }
        if (!Utils::isUnset($request->staffId)) {
            $query['staffId'] = $request->staffId;
        }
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
            'action' => 'SyncSignEvent',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/syncSignEvent',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SyncSignEventResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 同步签署事件
     *  *
     * @param SyncSignEventRequest $request SyncSignEventRequest
     *
     * @return SyncSignEventResponse SyncSignEventResponse
     */
    public function syncSignEvent($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SyncSignEventHeaders([]);

        return $this->syncSignEventWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 修改更新审查清单里的自定义规则
     *  *
     * @param string                     $checklistId
     * @param string                     $ruleId
     * @param UpdateChecklistRuleRequest $request     UpdateChecklistRuleRequest
     * @param UpdateChecklistRuleHeaders $headers     UpdateChecklistRuleHeaders
     * @param RuntimeOptions             $runtime     runtime options for this request RuntimeOptions
     *
     * @return UpdateChecklistRuleResponse UpdateChecklistRuleResponse
     */
    public function updateChecklistRuleWithOptions($checklistId, $ruleId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->corpId)) {
            $body['corp_id'] = $request->corpId;
        }
        if (!Utils::isUnset($request->description)) {
            $body['description'] = $request->description;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->riskLevel)) {
            $body['risk_level'] = $request->riskLevel;
        }
        if (!Utils::isUnset($request->standpoint)) {
            $body['standpoint'] = $request->standpoint;
        }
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
            'action' => 'UpdateChecklistRule',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/api/review-rules/checklists/' . $checklistId . '/rules/' . $ruleId . '',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateChecklistRuleResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 修改更新审查清单里的自定义规则
     *  *
     * @param string                     $checklistId
     * @param string                     $ruleId
     * @param UpdateChecklistRuleRequest $request     UpdateChecklistRuleRequest
     *
     * @return UpdateChecklistRuleResponse UpdateChecklistRuleResponse
     */
    public function updateChecklistRule($checklistId, $ruleId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateChecklistRuleHeaders([]);

        return $this->updateChecklistRuleWithOptions($checklistId, $ruleId, $request, $headers, $runtime);
    }

    /**
     * @summary 更新修改自定义审查清单
     *  *
     * @param string                       $checklistId
     * @param UpdateReviewChecklistRequest $tmpReq      UpdateReviewChecklistRequest
     * @param UpdateReviewChecklistHeaders $headers     UpdateReviewChecklistHeaders
     * @param RuntimeOptions               $runtime     runtime options for this request RuntimeOptions
     *
     * @return UpdateReviewChecklistResponse UpdateReviewChecklistResponse
     */
    public function updateReviewChecklistWithOptions($checklistId, $tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new UpdateReviewChecklistShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->rules)) {
            $request->rulesShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->rules, 'rules', 'json');
        }
        $body = [];
        if (!Utils::isUnset($request->corpId)) {
            $body['corp_id'] = $request->corpId;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->rulesShrink)) {
            $body['rules'] = $request->rulesShrink;
        }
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
            'action' => 'UpdateReviewChecklist',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/api/review-rules/checklists/' . $checklistId . '',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateReviewChecklistResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新修改自定义审查清单
     *  *
     * @param string                       $checklistId
     * @param UpdateReviewChecklistRequest $request     UpdateReviewChecklistRequest
     *
     * @return UpdateReviewChecklistResponse UpdateReviewChecklistResponse
     */
    public function updateReviewChecklist($checklistId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateReviewChecklistHeaders([]);

        return $this->updateReviewChecklistWithOptions($checklistId, $request, $headers, $runtime);
    }

    /**
     * @summary 用户上传合同文件，发起解析
     *  *
     * @param UploadContractReviewByUrlRequest $request UploadContractReviewByUrlRequest
     * @param UploadContractReviewByUrlHeaders $headers UploadContractReviewByUrlHeaders
     * @param RuntimeOptions                   $runtime runtime options for this request RuntimeOptions
     *
     * @return UploadContractReviewByUrlResponse UploadContractReviewByUrlResponse
     */
    public function uploadContractReviewByUrlWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->fileUrl)) {
            $body['file_url'] = $request->fileUrl;
        }
        if (!Utils::isUnset($request->filename)) {
            $body['filename'] = $request->filename;
        }
        if (!Utils::isUnset($request->sessionId)) {
            $body['session_id'] = $request->sessionId;
        }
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
            'action' => 'UploadContractReviewByUrl',
            'version' => 'contract_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/contract/api/review/upload-by-url',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UploadContractReviewByUrlResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 用户上传合同文件，发起解析
     *  *
     * @param UploadContractReviewByUrlRequest $request UploadContractReviewByUrlRequest
     *
     * @return UploadContractReviewByUrlResponse UploadContractReviewByUrlResponse
     */
    public function uploadContractReviewByUrl($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UploadContractReviewByUrlHeaders([]);

        return $this->uploadContractReviewByUrlWithOptions($request, $headers, $runtime);
    }
}
