// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontract_1_0;

import com.aliyun.tea.*;
import com.aliyun.dingtalkcontract_1_0.models.*;

public class Client extends com.aliyun.teaopenapi.Client {

    public Client(com.aliyun.teaopenapi.models.Config config) throws Exception {
        super(config);
        final String __userAgentInitialEndpoint = super._endpoint;
        this._productId = "dingtalk";
        com.aliyun.gateway.dingtalk.Client gatewayClient = new com.aliyun.gateway.dingtalk.Client();
        this._spi = gatewayClient;
        this._endpointRule = "";
        if (com.aliyun.teautil.Common.empty(_endpoint)) {
            this._endpoint = "api.dingtalk.com";
            super._endpoint = this._endpoint;
        }

        try {
            java.lang.Object __uaAttributes = com.aliyun.teaopenapi.Client.class.getField("_attributeMap").get(this);
            if (__uaAttributes != null) {
                @SuppressWarnings("unchecked")
                java.util.Map<String, String> __uaMetadata = (java.util.Map<String, String>) __uaAttributes.getClass().getField("key").get(__uaAttributes);
                if (__uaMetadata != null) {
                    __uaMetadata.put("productVersion", __getProductVersion());
                    if (super._endpoint == null || super._endpoint.isEmpty()) {
                        __uaMetadata.put("endpointSource", "u");
                    } else if (!java.util.Objects.equals(super._endpoint, __userAgentInitialEndpoint)) {
                        __uaMetadata.put("endpointSource", "l");
                    } else {
                        __uaMetadata.put("endpointSource", "p");
                    }
                }
            }
        } catch (java.lang.ReflectiveOperationException | java.lang.RuntimeException | java.lang.LinkageError __uaUnavailable) {
            // Optional UA metadata must not prevent construction with an older core.
        }
    }

    private static String __getProductVersion() {
        try (java.io.InputStream input = Client.class.getResourceAsStream("sdk-ua/Client.properties")) {
            if (input != null) {
                java.util.Properties properties = new java.util.Properties();
                properties.load(input);
                String version = properties.getProperty("sdk.project.version");
                if (version != null && version.matches("[0-9][A-Za-z0-9._+-]{0,127}")) {
                    return version;
                }
            }
        } catch (java.io.IOException | java.lang.RuntimeException ignored) {
            // Missing or malformed optional metadata must not break the request.
        }
        return "u";
    }


    /**
     * <b>summary</b> : 
     * <p>相对方交易风险分析</p>
     * 
     * @param request AnalyzeSubjectTransactionRiskRequest
     * @param headers AnalyzeSubjectTransactionRiskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return AnalyzeSubjectTransactionRiskResponse
     */
    public AnalyzeSubjectTransactionRiskResponse analyzeSubjectTransactionRiskWithOptions(AnalyzeSubjectTransactionRiskRequest request, AnalyzeSubjectTransactionRiskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.contractId)) {
            query.put("contractId", request.contractId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            query.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.historyEndTime)) {
            query.put("historyEndTime", request.historyEndTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.historyStartTime)) {
            query.put("historyStartTime", request.historyStartTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.staffId)) {
            query.put("staffId", request.staffId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.subjectUniqueCode)) {
            query.put("subjectUniqueCode", request.subjectUniqueCode);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "AnalyzeSubjectTransactionRisk"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/subjects/transaction-risks/analyze"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new AnalyzeSubjectTransactionRiskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>相对方交易风险分析</p>
     * 
     * @param request AnalyzeSubjectTransactionRiskRequest
     * @return AnalyzeSubjectTransactionRiskResponse
     */
    public AnalyzeSubjectTransactionRiskResponse analyzeSubjectTransactionRisk(AnalyzeSubjectTransactionRiskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        AnalyzeSubjectTransactionRiskHeaders headers = new AnalyzeSubjectTransactionRiskHeaders();
        return this.analyzeSubjectTransactionRiskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>异步发起合同解析</p>
     * 
     * @param request AsyncCreateContractAnalysisRequest
     * @param headers AsyncCreateContractAnalysisHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return AsyncCreateContractAnalysisResponse
     */
    public AsyncCreateContractAnalysisResponse asyncCreateContractAnalysisWithOptions(AsyncCreateContractAnalysisRequest request, AsyncCreateContractAnalysisHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.fileInfo)) {
            body.put("fileInfo", request.fileInfo);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.originatorUserId)) {
            body.put("originatorUserId", request.originatorUserId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "AsyncCreateContractAnalysis"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/review/asyncCreateContractAnalysis"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new AsyncCreateContractAnalysisResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>异步发起合同解析</p>
     * 
     * @param request AsyncCreateContractAnalysisRequest
     * @return AsyncCreateContractAnalysisResponse
     */
    public AsyncCreateContractAnalysisResponse asyncCreateContractAnalysis(AsyncCreateContractAnalysisRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        AsyncCreateContractAnalysisHeaders headers = new AsyncCreateContractAnalysisHeaders();
        return this.asyncCreateContractAnalysisWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能法务取消合同审查</p>
     * 
     * @param request CancelContractReviewRequest
     * @param headers CancelContractReviewHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CancelContractReviewResponse
     */
    public CancelContractReviewResponse cancelContractReviewWithOptions(CancelContractReviewRequest request, CancelContractReviewHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.reviewType)) {
            body.put("reviewType", request.reviewType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.taskId)) {
            body.put("taskId", request.taskId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "CancelContractReview"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/review/cancel"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CancelContractReviewResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能法务取消合同审查</p>
     * 
     * @param request CancelContractReviewRequest
     * @return CancelContractReviewResponse
     */
    public CancelContractReviewResponse cancelContractReview(CancelContractReviewRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CancelContractReviewHeaders headers = new CancelContractReviewHeaders();
        return this.cancelContractReviewWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>取消审查工单接口</p>
     * 
     * @param request CancelReviewOrderRequest
     * @param headers CancelReviewOrderHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CancelReviewOrderResponse
     */
    public CancelReviewOrderResponse cancelReviewOrderWithOptions(CancelReviewOrderRequest request, CancelReviewOrderHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.endFiles)) {
            body.put("endFiles", request.endFiles);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.extension)) {
            body.put("extension", request.extension);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.orderId)) {
            body.put("orderId", request.orderId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "CancelReviewOrder"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/reviews/cancel"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CancelReviewOrderResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>取消审查工单接口</p>
     * 
     * @param request CancelReviewOrderRequest
     * @return CancelReviewOrderResponse
     */
    public CancelReviewOrderResponse cancelReviewOrder(CancelReviewOrderRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CancelReviewOrderHeaders headers = new CancelReviewOrderHeaders();
        return this.cancelReviewOrderWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询esign文件是否正常</p>
     * 
     * @param request CheckEsignFileRequest
     * @param headers CheckEsignFileHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CheckEsignFileResponse
     */
    public CheckEsignFileResponse checkEsignFileWithOptions(CheckEsignFileRequest request, CheckEsignFileHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fileId)) {
            body.put("fileId", request.fileId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.spaceId)) {
            body.put("spaceId", request.spaceId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.userId)) {
            body.put("userId", request.userId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "CheckEsignFile"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/esignFiles/check"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CheckEsignFileResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询esign文件是否正常</p>
     * 
     * @param request CheckEsignFileRequest
     * @return CheckEsignFileResponse
     */
    public CheckEsignFileResponse checkEsignFile(CheckEsignFileRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CheckEsignFileHeaders headers = new CheckEsignFileHeaders();
        return this.checkEsignFileWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>确认发起合同审查</p>
     * 
     * @param tmpReq ConfirmContractReviewRequest
     * @param headers ConfirmContractReviewHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ConfirmContractReviewResponse
     */
    public ConfirmContractReviewResponse confirmContractReviewWithOptions(ConfirmContractReviewRequest tmpReq, ConfirmContractReviewHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(tmpReq);
        ConfirmContractReviewShrinkRequest request = new ConfirmContractReviewShrinkRequest();
        com.aliyun.openapiutil.Client.convert(tmpReq, request);
        if (!com.aliyun.teautil.Common.isUnset(tmpReq.customRules)) {
            request.customRulesShrink = com.aliyun.openapiutil.Client.arrayToStringWithSpecifiedStyle(tmpReq.customRules, "custom_rules", "json");
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.action)) {
            body.put("action", request.action);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.checklistId)) {
            body.put("checklist_id", request.checklistId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contractType)) {
            body.put("contract_type", request.contractType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.customRulesShrink)) {
            body.put("custom_rules", request.customRulesShrink);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.reviewId)) {
            body.put("review_id", request.reviewId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.scale)) {
            body.put("scale", request.scale);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sessionId)) {
            body.put("session_id", request.sessionId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.standpoint)) {
            body.put("standpoint", request.standpoint);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "ConfirmContractReview"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/api/review/confirm"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ConfirmContractReviewResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>确认发起合同审查</p>
     * 
     * @param request ConfirmContractReviewRequest
     * @return ConfirmContractReviewResponse
     */
    public ConfirmContractReviewResponse confirmContractReview(ConfirmContractReviewRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ConfirmContractReviewHeaders headers = new ConfirmContractReviewHeaders();
        return this.confirmContractReviewWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>ai合同审查结果回调</p>
     * 
     * @param request ContractAiReviewResultNotifyRequest
     * @param headers ContractAiReviewResultNotifyHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ContractAiReviewResultNotifyResponse
     */
    public ContractAiReviewResultNotifyResponse contractAiReviewResultNotifyWithOptions(ContractAiReviewResultNotifyRequest request, ContractAiReviewResultNotifyHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.annotations)) {
            body.put("annotations", request.annotations);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contractAiReviewCorpId)) {
            body.put("contractAiReviewCorpId", request.contractAiReviewCorpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contractAiReviewId)) {
            body.put("contractAiReviewId", request.contractAiReviewId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.errorCode)) {
            body.put("errorCode", request.errorCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.errorMsg)) {
            body.put("errorMsg", request.errorMsg);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.extension)) {
            body.put("extension", request.extension);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.success)) {
            body.put("success", request.success);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "ContractAiReviewResultNotify"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/aiReviews/results/notify"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ContractAiReviewResultNotifyResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>ai合同审查结果回调</p>
     * 
     * @param request ContractAiReviewResultNotifyRequest
     * @return ContractAiReviewResultNotifyResponse
     */
    public ContractAiReviewResultNotifyResponse contractAiReviewResultNotify(ContractAiReviewResultNotifyRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ContractAiReviewResultNotifyHeaders headers = new ContractAiReviewResultNotifyHeaders();
        return this.contractAiReviewResultNotifyWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>合同权益核销</p>
     * 
     * @param request ContractBenefitConsumeRequest
     * @param headers ContractBenefitConsumeHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ContractBenefitConsumeResponse
     */
    public ContractBenefitConsumeResponse contractBenefitConsumeWithOptions(ContractBenefitConsumeRequest request, ContractBenefitConsumeHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.benefitPoint)) {
            body.put("benefitPoint", request.benefitPoint);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.bizRequestId)) {
            body.put("bizRequestId", request.bizRequestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.consumeQuota)) {
            body.put("consumeQuota", request.consumeQuota);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.extParams)) {
            body.put("extParams", request.extParams);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.isvCorpId)) {
            body.put("isvCorpId", request.isvCorpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.optUnionId)) {
            body.put("optUnionId", request.optUnionId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "ContractBenefitConsume"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/benefits/consume"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ContractBenefitConsumeResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>合同权益核销</p>
     * 
     * @param request ContractBenefitConsumeRequest
     * @return ContractBenefitConsumeResponse
     */
    public ContractBenefitConsumeResponse contractBenefitConsume(ContractBenefitConsumeRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ContractBenefitConsumeHeaders headers = new ContractBenefitConsumeHeaders();
        return this.contractBenefitConsumeWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>在审查清单里创建自定义规则</p>
     * 
     * @param tmpReq CreateChecklistRuleRequest
     * @param headers CreateChecklistRuleHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateChecklistRuleResponse
     */
    public CreateChecklistRuleResponse createChecklistRuleWithOptions(String checklistId, CreateChecklistRuleRequest tmpReq, CreateChecklistRuleHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(tmpReq);
        CreateChecklistRuleShrinkRequest request = new CreateChecklistRuleShrinkRequest();
        com.aliyun.openapiutil.Client.convert(tmpReq, request);
        if (!com.aliyun.teautil.Common.isUnset(tmpReq.items)) {
            request.itemsShrink = com.aliyun.openapiutil.Client.arrayToStringWithSpecifiedStyle(tmpReq.items, "items", "json");
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.contractType)) {
            body.put("contract_type", request.contractType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corp_id", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.description)) {
            body.put("description", request.description);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.itemsShrink)) {
            body.put("items", request.itemsShrink);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.name)) {
            body.put("name", request.name);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.riskLevel)) {
            body.put("risk_level", request.riskLevel);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.standpoint)) {
            body.put("standpoint", request.standpoint);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "CreateChecklistRule"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/api/review-rules/checklists/" + checklistId + "/rules"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateChecklistRuleResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>在审查清单里创建自定义规则</p>
     * 
     * @param request CreateChecklistRuleRequest
     * @return CreateChecklistRuleResponse
     */
    public CreateChecklistRuleResponse createChecklistRule(String checklistId, CreateChecklistRuleRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateChecklistRuleHeaders headers = new CreateChecklistRuleHeaders();
        return this.createChecklistRuleWithOptions(checklistId, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>创建合同比对任务</p>
     * 
     * @param request CreateContractAppsCompareTaskRequest
     * @param headers CreateContractAppsCompareTaskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateContractAppsCompareTaskResponse
     */
    public CreateContractAppsCompareTaskResponse createContractAppsCompareTaskWithOptions(CreateContractAppsCompareTaskRequest request, CreateContractAppsCompareTaskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.comparativeFile)) {
            body.put("comparativeFile", request.comparativeFile);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.comparativeFileDownloadUrl)) {
            body.put("comparativeFileDownloadUrl", request.comparativeFileDownloadUrl);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.comparativeFileName)) {
            body.put("comparativeFileName", request.comparativeFileName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fileSource)) {
            body.put("fileSource", request.fileSource);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.standardFile)) {
            body.put("standardFile", request.standardFile);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.standardFileDownloadUrl)) {
            body.put("standardFileDownloadUrl", request.standardFileDownloadUrl);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.standardFileName)) {
            body.put("standardFileName", request.standardFileName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            body.put("unionId", request.unionId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "CreateContractAppsCompareTask"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/apps/comparisonTasks"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateContractAppsCompareTaskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>创建合同比对任务</p>
     * 
     * @param request CreateContractAppsCompareTaskRequest
     * @return CreateContractAppsCompareTaskResponse
     */
    public CreateContractAppsCompareTaskResponse createContractAppsCompareTask(CreateContractAppsCompareTaskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateContractAppsCompareTaskHeaders headers = new CreateContractAppsCompareTaskHeaders();
        return this.createContractAppsCompareTaskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>创建合同提取任务</p>
     * 
     * @param request CreateContractAppsExtractTaskRequest
     * @param headers CreateContractAppsExtractTaskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateContractAppsExtractTaskResponse
     */
    public CreateContractAppsExtractTaskResponse createContractAppsExtractTaskWithOptions(CreateContractAppsExtractTaskRequest request, CreateContractAppsExtractTaskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.contractFile)) {
            body.put("contractFile", request.contractFile);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contractFileDownloadUrl)) {
            body.put("contractFileDownloadUrl", request.contractFileDownloadUrl);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contractFileName)) {
            body.put("contractFileName", request.contractFileName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.extractKeys)) {
            body.put("extractKeys", request.extractKeys);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fileSource)) {
            body.put("fileSource", request.fileSource);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            body.put("unionId", request.unionId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "CreateContractAppsExtractTask"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/apps/extractTasks"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateContractAppsExtractTaskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>创建合同提取任务</p>
     * 
     * @param request CreateContractAppsExtractTaskRequest
     * @return CreateContractAppsExtractTaskResponse
     */
    public CreateContractAppsExtractTaskResponse createContractAppsExtractTask(CreateContractAppsExtractTaskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateContractAppsExtractTaskHeaders headers = new CreateContractAppsExtractTaskHeaders();
        return this.createContractAppsExtractTaskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>创建合同审查任务</p>
     * 
     * @param request CreateContractAppsReviewTaskRequest
     * @param headers CreateContractAppsReviewTaskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateContractAppsReviewTaskResponse
     */
    public CreateContractAppsReviewTaskResponse createContractAppsReviewTaskWithOptions(CreateContractAppsReviewTaskRequest request, CreateContractAppsReviewTaskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.contractFile)) {
            body.put("contractFile", request.contractFile);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contractFileDownloadUrl)) {
            body.put("contractFileDownloadUrl", request.contractFileDownloadUrl);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contractFileName)) {
            body.put("contractFileName", request.contractFileName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fileSource)) {
            body.put("fileSource", request.fileSource);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.reviewCustomRules)) {
            body.put("reviewCustomRules", request.reviewCustomRules);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.ruleType)) {
            body.put("ruleType", request.ruleType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.standpoint)) {
            body.put("standpoint", request.standpoint);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            body.put("unionId", request.unionId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "CreateContractAppsReviewTask"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/apps/reviewTasks"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateContractAppsReviewTaskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>创建合同审查任务</p>
     * 
     * @param request CreateContractAppsReviewTaskRequest
     * @return CreateContractAppsReviewTaskResponse
     */
    public CreateContractAppsReviewTaskResponse createContractAppsReviewTask(CreateContractAppsReviewTaskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateContractAppsReviewTaskHeaders headers = new CreateContractAppsReviewTaskHeaders();
        return this.createContractAppsReviewTaskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>创建合同条款抽取任务</p>
     * 
     * @param request CreateContractAppsTermsExtractEaskRequest
     * @param headers CreateContractAppsTermsExtractEaskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateContractAppsTermsExtractEaskResponse
     */
    public CreateContractAppsTermsExtractEaskResponse createContractAppsTermsExtractEaskWithOptions(CreateContractAppsTermsExtractEaskRequest request, CreateContractAppsTermsExtractEaskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.contractFile)) {
            body.put("contractFile", request.contractFile);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contractFileDownloadUrl)) {
            body.put("contractFileDownloadUrl", request.contractFileDownloadUrl);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contractFileName)) {
            body.put("contractFileName", request.contractFileName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.extractRules)) {
            body.put("extractRules", request.extractRules);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fileSource)) {
            body.put("fileSource", request.fileSource);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            body.put("unionId", request.unionId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "CreateContractAppsTermsExtractEask"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/apps/termsExtractTasks"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateContractAppsTermsExtractEaskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>创建合同条款抽取任务</p>
     * 
     * @param request CreateContractAppsTermsExtractEaskRequest
     * @return CreateContractAppsTermsExtractEaskResponse
     */
    public CreateContractAppsTermsExtractEaskResponse createContractAppsTermsExtractEask(CreateContractAppsTermsExtractEaskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateContractAppsTermsExtractEaskHeaders headers = new CreateContractAppsTermsExtractEaskHeaders();
        return this.createContractAppsTermsExtractEaskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>创建合同比对任务</p>
     * 
     * @param request CreateContractCompareTaskRequest
     * @param headers CreateContractCompareTaskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateContractCompareTaskResponse
     */
    public CreateContractCompareTaskResponse createContractCompareTaskWithOptions(CreateContractCompareTaskRequest request, CreateContractCompareTaskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.comparativeFile)) {
            body.put("comparativeFile", request.comparativeFile);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.comparativeFileDownloadUrl)) {
            body.put("comparativeFileDownloadUrl", request.comparativeFileDownloadUrl);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.comparativeFileName)) {
            body.put("comparativeFileName", request.comparativeFileName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fileSource)) {
            body.put("fileSource", request.fileSource);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.standardFile)) {
            body.put("standardFile", request.standardFile);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.standardFileDownloadUrl)) {
            body.put("standardFileDownloadUrl", request.standardFileDownloadUrl);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.standardFileName)) {
            body.put("standardFileName", request.standardFileName);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "CreateContractCompareTask"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/comparisonTasks"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateContractCompareTaskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>创建合同比对任务</p>
     * 
     * @param request CreateContractCompareTaskRequest
     * @return CreateContractCompareTaskResponse
     */
    public CreateContractCompareTaskResponse createContractCompareTask(CreateContractCompareTaskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateContractCompareTaskHeaders headers = new CreateContractCompareTaskHeaders();
        return this.createContractCompareTaskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>创建合同提取任务</p>
     * 
     * @param request CreateContractExtractTaskRequest
     * @param headers CreateContractExtractTaskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateContractExtractTaskResponse
     */
    public CreateContractExtractTaskResponse createContractExtractTaskWithOptions(CreateContractExtractTaskRequest request, CreateContractExtractTaskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.contractFile)) {
            body.put("contractFile", request.contractFile);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contractFileDownloadUrl)) {
            body.put("contractFileDownloadUrl", request.contractFileDownloadUrl);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contractFileName)) {
            body.put("contractFileName", request.contractFileName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.extractKeys)) {
            body.put("extractKeys", request.extractKeys);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fileSource)) {
            body.put("fileSource", request.fileSource);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "CreateContractExtractTask"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/extractTasks"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateContractExtractTaskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>创建合同提取任务</p>
     * 
     * @param request CreateContractExtractTaskRequest
     * @return CreateContractExtractTaskResponse
     */
    public CreateContractExtractTaskResponse createContractExtractTask(CreateContractExtractTaskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateContractExtractTaskHeaders headers = new CreateContractExtractTaskHeaders();
        return this.createContractExtractTaskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能法务发起合同审查</p>
     * 
     * @param request CreateContractReviewRequest
     * @param headers CreateContractReviewHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateContractReviewResponse
     */
    public CreateContractReviewResponse createContractReviewWithOptions(CreateContractReviewRequest request, CreateContractReviewHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.companyList)) {
            body.put("companyList", request.companyList);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.customReviewRules)) {
            body.put("customReviewRules", request.customReviewRules);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fileInfo)) {
            body.put("fileInfo", request.fileInfo);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.originatorUserId)) {
            body.put("originatorUserId", request.originatorUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.reviewPosition)) {
            body.put("reviewPosition", request.reviewPosition);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.reviewResultType)) {
            body.put("reviewResultType", request.reviewResultType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.reviewType)) {
            body.put("reviewType", request.reviewType);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "CreateContractReview"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/review/create"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateContractReviewResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能法务发起合同审查</p>
     * 
     * @param request CreateContractReviewRequest
     * @return CreateContractReviewResponse
     */
    public CreateContractReviewResponse createContractReview(CreateContractReviewRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateContractReviewHeaders headers = new CreateContractReviewHeaders();
        return this.createContractReviewWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>创建合同审查任务</p>
     * 
     * @param request CreateContractReviewTaskRequest
     * @param headers CreateContractReviewTaskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateContractReviewTaskResponse
     */
    public CreateContractReviewTaskResponse createContractReviewTaskWithOptions(CreateContractReviewTaskRequest request, CreateContractReviewTaskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.contractFile)) {
            body.put("contractFile", request.contractFile);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contractFileDownloadUrl)) {
            body.put("contractFileDownloadUrl", request.contractFileDownloadUrl);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contractFileName)) {
            body.put("contractFileName", request.contractFileName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fileSource)) {
            body.put("fileSource", request.fileSource);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.reviewCustomRules)) {
            body.put("reviewCustomRules", request.reviewCustomRules);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.ruleType)) {
            body.put("ruleType", request.ruleType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.standpoint)) {
            body.put("standpoint", request.standpoint);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "CreateContractReviewTask"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/reviewTasks"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateContractReviewTaskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>创建合同审查任务</p>
     * 
     * @param request CreateContractReviewTaskRequest
     * @return CreateContractReviewTaskResponse
     */
    public CreateContractReviewTaskResponse createContractReviewTask(CreateContractReviewTaskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateContractReviewTaskHeaders headers = new CreateContractReviewTaskHeaders();
        return this.createContractReviewTaskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>创建自定义审查清单</p>
     * 
     * @param tmpReq CreateReviewChecklistRequest
     * @param headers CreateReviewChecklistHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateReviewChecklistResponse
     */
    public CreateReviewChecklistResponse createReviewChecklistWithOptions(CreateReviewChecklistRequest tmpReq, CreateReviewChecklistHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(tmpReq);
        CreateReviewChecklistShrinkRequest request = new CreateReviewChecklistShrinkRequest();
        com.aliyun.openapiutil.Client.convert(tmpReq, request);
        if (!com.aliyun.teautil.Common.isUnset(tmpReq.rules)) {
            request.rulesShrink = com.aliyun.openapiutil.Client.arrayToStringWithSpecifiedStyle(tmpReq.rules, "rules", "json");
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corp_id", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.name)) {
            body.put("name", request.name);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.rulesShrink)) {
            body.put("rules", request.rulesShrink);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "CreateReviewChecklist"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/api/review-rules/checklists"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateReviewChecklistResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>创建自定义审查清单</p>
     * 
     * @param request CreateReviewChecklistRequest
     * @return CreateReviewChecklistResponse
     */
    public CreateReviewChecklistResponse createReviewChecklist(CreateReviewChecklistRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateReviewChecklistHeaders headers = new CreateReviewChecklistHeaders();
        return this.createReviewChecklistWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>创建签署流程</p>
     * 
     * @param request CreateSignFlowRequest
     * @param headers CreateSignFlowHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateSignFlowResponse
     */
    public CreateSignFlowResponse createSignFlowWithOptions(CreateSignFlowRequest request, CreateSignFlowHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizFlowId)) {
            body.put("bizFlowId", request.bizFlowId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signDocs)) {
            body.put("signDocs", request.signDocs);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signFlowConfig)) {
            body.put("signFlowConfig", request.signFlowConfig);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signFlowInitiator)) {
            body.put("signFlowInitiator", request.signFlowInitiator);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signers)) {
            body.put("signers", request.signers);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "CreateSignFlow"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/dingEsign/signFlow"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateSignFlowResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>创建签署流程</p>
     * 
     * @param request CreateSignFlowRequest
     * @return CreateSignFlowResponse
     */
    public CreateSignFlowResponse createSignFlow(CreateSignFlowRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateSignFlowHeaders headers = new CreateSignFlowHeaders();
        return this.createSignFlowWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>模版合成文件任务创建接口</p>
     * 
     * @param request CreateTemplateProcessTaskRequest
     * @param headers CreateTemplateProcessTaskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateTemplateProcessTaskResponse
     */
    public CreateTemplateProcessTaskResponse createTemplateProcessTaskWithOptions(CreateTemplateProcessTaskRequest request, CreateTemplateProcessTaskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.fillData)) {
            body.put("fillData", request.fillData);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.formId)) {
            body.put("formId", request.formId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.mode)) {
            body.put("mode", request.mode);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "CreateTemplateProcessTask"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/template/file/createTask"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateTemplateProcessTaskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>模版合成文件任务创建接口</p>
     * 
     * @param request CreateTemplateProcessTaskRequest
     * @return CreateTemplateProcessTaskResponse
     */
    public CreateTemplateProcessTaskResponse createTemplateProcessTask(CreateTemplateProcessTaskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateTemplateProcessTaskHeaders headers = new CreateTemplateProcessTaskHeaders();
        return this.createTemplateProcessTaskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>通过模板发起电子签署流程</p>
     * 
     * @param request CreateTemplateSignFlowRequest
     * @param headers CreateTemplateSignFlowHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateTemplateSignFlowResponse
     */
    public CreateTemplateSignFlowResponse createTemplateSignFlowWithOptions(CreateTemplateSignFlowRequest request, CreateTemplateSignFlowHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizFlowId)) {
            body.put("bizFlowId", request.bizFlowId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fillerAssignments)) {
            body.put("fillerAssignments", request.fillerAssignments);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.prefillData)) {
            body.put("prefillData", request.prefillData);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signFlowConfig)) {
            body.put("signFlowConfig", request.signFlowConfig);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signFlowInitiator)) {
            body.put("signFlowInitiator", request.signFlowInitiator);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signerAssignments)) {
            body.put("signerAssignments", request.signerAssignments);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.templateId)) {
            body.put("templateId", request.templateId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.userId)) {
            body.put("userId", request.userId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.versionId)) {
            body.put("versionId", request.versionId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "CreateTemplateSignFlow"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/dingEsign/templateSignFlow"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateTemplateSignFlowResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>通过模板发起电子签署流程</p>
     * 
     * @param request CreateTemplateSignFlowRequest
     * @return CreateTemplateSignFlowResponse
     */
    public CreateTemplateSignFlowResponse createTemplateSignFlow(CreateTemplateSignFlowRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateTemplateSignFlowHeaders headers = new CreateTemplateSignFlowHeaders();
        return this.createTemplateSignFlowWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>删除审查清单里的自定义规则</p>
     * 
     * @param request DeleteChecklistRuleRequest
     * @param headers DeleteChecklistRuleHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return DeleteChecklistRuleResponse
     */
    public DeleteChecklistRuleResponse deleteChecklistRuleWithOptions(String ruleId, String checklistId, DeleteChecklistRuleRequest request, DeleteChecklistRuleHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders)
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "DeleteChecklistRule"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/api/review-rules/checklists/" + checklistId + "/rules/" + ruleId + ""),
            new TeaPair("method", "DELETE"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new DeleteChecklistRuleResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>删除审查清单里的自定义规则</p>
     * 
     * @param request DeleteChecklistRuleRequest
     * @return DeleteChecklistRuleResponse
     */
    public DeleteChecklistRuleResponse deleteChecklistRule(String ruleId, String checklistId, DeleteChecklistRuleRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        DeleteChecklistRuleHeaders headers = new DeleteChecklistRuleHeaders();
        return this.deleteChecklistRuleWithOptions(ruleId, checklistId, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>删除自定义审查清单</p>
     * 
     * @param request DeleteReviewChecklistRequest
     * @param headers DeleteReviewChecklistHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return DeleteReviewChecklistResponse
     */
    public DeleteReviewChecklistResponse deleteReviewChecklistWithOptions(String checklistId, DeleteReviewChecklistRequest request, DeleteReviewChecklistHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders)
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "DeleteReviewChecklist"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/api/review-rules/checklists/" + checklistId + ""),
            new TeaPair("method", "DELETE"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new DeleteReviewChecklistResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>删除自定义审查清单</p>
     * 
     * @param request DeleteReviewChecklistRequest
     * @return DeleteReviewChecklistResponse
     */
    public DeleteReviewChecklistResponse deleteReviewChecklist(String checklistId, DeleteReviewChecklistRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        DeleteReviewChecklistHeaders headers = new DeleteReviewChecklistHeaders();
        return this.deleteReviewChecklistWithOptions(checklistId, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>天谷侧查询审批单</p>
     * 
     * @param request EsignQueryApprovalInfoRequest
     * @param headers EsignQueryApprovalInfoHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return EsignQueryApprovalInfoResponse
     */
    public EsignQueryApprovalInfoResponse esignQueryApprovalInfoWithOptions(EsignQueryApprovalInfoRequest request, EsignQueryApprovalInfoHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.esignFlowId)) {
            body.put("esignFlowId", request.esignFlowId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            body.put("unionId", request.unionId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "EsignQueryApprovalInfo"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/esign/approvalInfos/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new EsignQueryApprovalInfoResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>天谷侧查询审批单</p>
     * 
     * @param request EsignQueryApprovalInfoRequest
     * @return EsignQueryApprovalInfoResponse
     */
    public EsignQueryApprovalInfoResponse esignQueryApprovalInfo(EsignQueryApprovalInfoRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        EsignQueryApprovalInfoHeaders headers = new EsignQueryApprovalInfoHeaders();
        return this.esignQueryApprovalInfoWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>天谷侧查询授权信息接口</p>
     * 
     * @param request EsignQueryGrantInfoRequest
     * @param headers EsignQueryGrantInfoHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return EsignQueryGrantInfoResponse
     */
    public EsignQueryGrantInfoResponse esignQueryGrantInfoWithOptions(EsignQueryGrantInfoRequest request, EsignQueryGrantInfoHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.extension)) {
            body.put("extension", request.extension);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            body.put("unionId", request.unionId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "EsignQueryGrantInfo"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/esign/anthInfos/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new EsignQueryGrantInfoResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>天谷侧查询授权信息接口</p>
     * 
     * @param request EsignQueryGrantInfoRequest
     * @return EsignQueryGrantInfoResponse
     */
    public EsignQueryGrantInfoResponse esignQueryGrantInfo(EsignQueryGrantInfoRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        EsignQueryGrantInfoHeaders headers = new EsignQueryGrantInfoHeaders();
        return this.esignQueryGrantInfoWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>天谷侧查询获取免登信息</p>
     * 
     * @param request EsignQueryIdentityByTicketRequest
     * @param headers EsignQueryIdentityByTicketHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return EsignQueryIdentityByTicketResponse
     */
    public EsignQueryIdentityByTicketResponse esignQueryIdentityByTicketWithOptions(EsignQueryIdentityByTicketRequest request, EsignQueryIdentityByTicketHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.extension)) {
            body.put("extension", request.extension);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.ticket)) {
            body.put("ticket", request.ticket);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "EsignQueryIdentityByTicket"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/esign/tickets/identities/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new EsignQueryIdentityByTicketResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>天谷侧查询获取免登信息</p>
     * 
     * @param request EsignQueryIdentityByTicketRequest
     * @return EsignQueryIdentityByTicketResponse
     */
    public EsignQueryIdentityByTicketResponse esignQueryIdentityByTicket(EsignQueryIdentityByTicketRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        EsignQueryIdentityByTicketHeaders headers = new EsignQueryIdentityByTicketHeaders();
        return this.esignQueryIdentityByTicketWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>e签宝电子签事件同步回传接口</p>
     * 
     * @param request EsignSyncEventRequest
     * @param headers EsignSyncEventHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return EsignSyncEventResponse
     */
    public EsignSyncEventResponse esignSyncEventWithOptions(EsignSyncEventRequest request, EsignSyncEventHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.action)) {
            body.put("action", request.action);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.esignData)) {
            body.put("esignData", request.esignData);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.extension)) {
            body.put("extension", request.extension);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            body.put("unionId", request.unionId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "EsignSyncEvent"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/esign/events/sync"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new EsignSyncEventResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>e签宝电子签事件同步回传接口</p>
     * 
     * @param request EsignSyncEventRequest
     * @return EsignSyncEventResponse
     */
    public EsignSyncEventResponse esignSyncEvent(EsignSyncEventRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        EsignSyncEventHeaders headers = new EsignSyncEventHeaders();
        return this.esignSyncEventWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>校验钉钉用户能否访问e签宝页面接口</p>
     * 
     * @param request EsignUserVerifyRequest
     * @param headers EsignUserVerifyHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return EsignUserVerifyResponse
     */
    public EsignUserVerifyResponse esignUserVerifyWithOptions(EsignUserVerifyRequest request, EsignUserVerifyHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            body.put("unionId", request.unionId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "EsignUserVerify"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/esign/user/verify"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new EsignUserVerifyResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>校验钉钉用户能否访问e签宝页面接口</p>
     * 
     * @param request EsignUserVerifyRequest
     * @return EsignUserVerifyResponse
     */
    public EsignUserVerifyResponse esignUserVerify(EsignUserVerifyRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        EsignUserVerifyHeaders headers = new EsignUserVerifyHeaders();
        return this.esignUserVerifyWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>完成工单审查接口</p>
     * 
     * @param request FinishReviewOrderRequest
     * @param headers FinishReviewOrderHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return FinishReviewOrderResponse
     */
    public FinishReviewOrderResponse finishReviewOrderWithOptions(FinishReviewOrderRequest request, FinishReviewOrderHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.endFiles)) {
            body.put("endFiles", request.endFiles);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.extension)) {
            body.put("extension", request.extension);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.orderId)) {
            body.put("orderId", request.orderId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "FinishReviewOrder"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/reviews/finish"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new FinishReviewOrderResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>完成工单审查接口</p>
     * 
     * @param request FinishReviewOrderRequest
     * @return FinishReviewOrderResponse
     */
    public FinishReviewOrderResponse finishReviewOrder(FinishReviewOrderRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        FinishReviewOrderHeaders headers = new FinishReviewOrderHeaders();
        return this.finishReviewOrderWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>异步发起合同解析结果</p>
     * 
     * @param request GetAsyncCreateContractAnalysisRequest
     * @param headers GetAsyncCreateContractAnalysisHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetAsyncCreateContractAnalysisResponse
     */
    public GetAsyncCreateContractAnalysisResponse getAsyncCreateContractAnalysisWithOptions(GetAsyncCreateContractAnalysisRequest request, GetAsyncCreateContractAnalysisHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.fileInfo)) {
            body.put("fileInfo", request.fileInfo);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.originatorUserId)) {
            body.put("originatorUserId", request.originatorUserId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "GetAsyncCreateContractAnalysis"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/review/getAsyncContractAnalysisResult"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetAsyncCreateContractAnalysisResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>异步发起合同解析结果</p>
     * 
     * @param request GetAsyncCreateContractAnalysisRequest
     * @return GetAsyncCreateContractAnalysisResponse
     */
    public GetAsyncCreateContractAnalysisResponse getAsyncCreateContractAnalysis(GetAsyncCreateContractAnalysisRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetAsyncCreateContractAnalysisHeaders headers = new GetAsyncCreateContractAnalysisHeaders();
        return this.getAsyncCreateContractAnalysisWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取合同解析结果</p>
     * 
     * @param request GetContractAnalysisResultRequest
     * @param headers GetContractAnalysisResultHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetContractAnalysisResultResponse
     */
    public GetContractAnalysisResultResponse getContractAnalysisResultWithOptions(GetContractAnalysisResultRequest request, GetContractAnalysisResultHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.fileInfo)) {
            body.put("fileInfo", request.fileInfo);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.originatorUserId)) {
            body.put("originatorUserId", request.originatorUserId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "GetContractAnalysisResult"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/review/getContractAnalysisResult"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetContractAnalysisResultResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取合同解析结果</p>
     * 
     * @param request GetContractAnalysisResultRequest
     * @return GetContractAnalysisResultResponse
     */
    public GetContractAnalysisResultResponse getContractAnalysisResult(GetContractAnalysisResultRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetContractAnalysisResultHeaders headers = new GetContractAnalysisResultHeaders();
        return this.getContractAnalysisResultWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能法务查询合同审查权益</p>
     * 
     * @param request GetContractReviewBenefitRequest
     * @param headers GetContractReviewBenefitHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetContractReviewBenefitResponse
     */
    public GetContractReviewBenefitResponse getContractReviewBenefitWithOptions(GetContractReviewBenefitRequest request, GetContractReviewBenefitHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.reviewType)) {
            body.put("reviewType", request.reviewType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.taskId)) {
            body.put("taskId", request.taskId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "GetContractReviewBenefit"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/review/getBenefit"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetContractReviewBenefitResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能法务查询合同审查权益</p>
     * 
     * @param request GetContractReviewBenefitRequest
     * @return GetContractReviewBenefitResponse
     */
    public GetContractReviewBenefitResponse getContractReviewBenefit(GetContractReviewBenefitRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetContractReviewBenefitHeaders headers = new GetContractReviewBenefitHeaders();
        return this.getContractReviewBenefitWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能法务查询合同审查结果</p>
     * 
     * @param tmpReq GetContractReviewResultRequest
     * @param headers GetContractReviewResultHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetContractReviewResultResponse
     */
    public GetContractReviewResultResponse getContractReviewResultWithOptions(GetContractReviewResultRequest tmpReq, GetContractReviewResultHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(tmpReq);
        GetContractReviewResultShrinkRequest request = new GetContractReviewResultShrinkRequest();
        com.aliyun.openapiutil.Client.convert(tmpReq, request);
        if (!com.aliyun.teautil.Common.isUnset(tmpReq.body)) {
            request.bodyShrink = com.aliyun.openapiutil.Client.arrayToStringWithSpecifiedStyle(tmpReq.body, "body", "json");
        }

        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bodyShrink)) {
            query.put("body", request.bodyShrink);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "GetContractReviewResult"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/review/getResult"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetContractReviewResultResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能法务查询合同审查结果</p>
     * 
     * @param request GetContractReviewResultRequest
     * @return GetContractReviewResultResponse
     */
    public GetContractReviewResultResponse getContractReviewResult(GetContractReviewResultRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetContractReviewResultHeaders headers = new GetContractReviewResultHeaders();
        return this.getContractReviewResultWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取合同的审查结果</p>
     * 
     * @param request GetContractReviewResultsRequest
     * @param headers GetContractReviewResultsHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetContractReviewResultsResponse
     */
    public GetContractReviewResultsResponse getContractReviewResultsWithOptions(GetContractReviewResultsRequest request, GetContractReviewResultsHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.reviewId)) {
            query.put("review_id", request.reviewId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sessionId)) {
            query.put("session_id", request.sessionId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "GetContractReviewResults"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/api/review/result"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetContractReviewResultsResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取合同的审查结果</p>
     * 
     * @param request GetContractReviewResultsRequest
     * @return GetContractReviewResultsResponse
     */
    public GetContractReviewResultsResponse getContractReviewResults(GetContractReviewResultsRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetContractReviewResultsHeaders headers = new GetContractReviewResultsHeaders();
        return this.getContractReviewResultsWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取合同的审查状态</p>
     * 
     * @param request GetContractReviewStatusRequest
     * @param headers GetContractReviewStatusHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetContractReviewStatusResponse
     */
    public GetContractReviewStatusResponse getContractReviewStatusWithOptions(GetContractReviewStatusRequest request, GetContractReviewStatusHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.reviewId)) {
            query.put("review_id", request.reviewId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sessionId)) {
            query.put("session_id", request.sessionId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "GetContractReviewStatus"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/api/review/status"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetContractReviewStatusResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取合同的审查状态</p>
     * 
     * @param request GetContractReviewStatusRequest
     * @return GetContractReviewStatusResponse
     */
    public GetContractReviewStatusResponse getContractReviewStatus(GetContractReviewStatusRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetContractReviewStatusHeaders headers = new GetContractReviewStatusHeaders();
        return this.getContractReviewStatusWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取合同主体风险结果</p>
     * 
     * @param request GetContractSubjectRiskResultRequest
     * @param headers GetContractSubjectRiskResultHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetContractSubjectRiskResultResponse
     */
    public GetContractSubjectRiskResultResponse getContractSubjectRiskResultWithOptions(GetContractSubjectRiskResultRequest request, GetContractSubjectRiskResultHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.reviewType)) {
            body.put("reviewType", request.reviewType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.taskId)) {
            body.put("taskId", request.taskId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "GetContractSubjectRiskResult"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/review/getSubjectRiskResult"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetContractSubjectRiskResultResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取合同主体风险结果</p>
     * 
     * @param request GetContractSubjectRiskResultRequest
     * @return GetContractSubjectRiskResultResponse
     */
    public GetContractSubjectRiskResultResponse getContractSubjectRiskResult(GetContractSubjectRiskResultRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetContractSubjectRiskResultHeaders headers = new GetContractSubjectRiskResultHeaders();
        return this.getContractSubjectRiskResultWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取流程文件下载地址</p>
     * 
     * @param request GetFileDownloadUrlRequest
     * @param headers GetFileDownloadUrlHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetFileDownloadUrlResponse
     */
    public GetFileDownloadUrlResponse getFileDownloadUrlWithOptions(GetFileDownloadUrlRequest request, GetFileDownloadUrlHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizFlowId)) {
            body.put("bizFlowId", request.bizFlowId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fileId)) {
            body.put("fileId", request.fileId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signFlowId)) {
            body.put("signFlowId", request.signFlowId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "GetFileDownloadUrl"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/dingEsign/signFlow/files/downloadUrls"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetFileDownloadUrlResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取流程文件下载地址</p>
     * 
     * @param request GetFileDownloadUrlRequest
     * @return GetFileDownloadUrlResponse
     */
    public GetFileDownloadUrlResponse getFileDownloadUrl(GetFileDownloadUrlRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetFileDownloadUrlHeaders headers = new GetFileDownloadUrlHeaders();
        return this.getFileDownloadUrlWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取自定义审查清单</p>
     * 
     * @param request GetReviewChecklistRequest
     * @param headers GetReviewChecklistHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetReviewChecklistResponse
     */
    public GetReviewChecklistResponse getReviewChecklistWithOptions(String checklistId, GetReviewChecklistRequest request, GetReviewChecklistHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders)
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "GetReviewChecklist"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/api/review-rules/checklists/" + checklistId + ""),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetReviewChecklistResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取自定义审查清单</p>
     * 
     * @param request GetReviewChecklistRequest
     * @return GetReviewChecklistResponse
     */
    public GetReviewChecklistResponse getReviewChecklist(String checklistId, GetReviewChecklistRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetReviewChecklistHeaders headers = new GetReviewChecklistHeaders();
        return this.getReviewChecklistWithOptions(checklistId, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>列出企业审查清单</p>
     * 
     * @param request ListReviewChecklistsRequest
     * @param headers ListReviewChecklistsHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ListReviewChecklistsResponse
     */
    public ListReviewChecklistsResponse listReviewChecklistsWithOptions(ListReviewChecklistsRequest request, ListReviewChecklistsHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders)
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "ListReviewChecklists"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/api/review-rules/checklists"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ListReviewChecklistsResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>列出企业审查清单</p>
     * 
     * @param request ListReviewChecklistsRequest
     * @return ListReviewChecklistsResponse
     */
    public ListReviewChecklistsResponse listReviewChecklists(ListReviewChecklistsRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ListReviewChecklistsHeaders headers = new ListReviewChecklistsHeaders();
        return this.listReviewChecklistsWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>开通电子签免费试用</p>
     * 
     * @param request OpenEsignFreeTrailRequest
     * @param headers OpenEsignFreeTrailHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return OpenEsignFreeTrailResponse
     */
    public OpenEsignFreeTrailResponse openEsignFreeTrailWithOptions(OpenEsignFreeTrailRequest request, OpenEsignFreeTrailHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.extension)) {
            body.put("extension", request.extension);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "OpenEsignFreeTrail"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/openEsignFreeTrail"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new OpenEsignFreeTrailResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>开通电子签免费试用</p>
     * 
     * @param request OpenEsignFreeTrailRequest
     * @return OpenEsignFreeTrailResponse
     */
    public OpenEsignFreeTrailResponse openEsignFreeTrail(OpenEsignFreeTrailRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        OpenEsignFreeTrailHeaders headers = new OpenEsignFreeTrailHeaders();
        return this.openEsignFreeTrailWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>e签宝查询智能合同版本接口</p>
     * 
     * @param request QueryAdvancedContractVersionRequest
     * @param headers QueryAdvancedContractVersionHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryAdvancedContractVersionResponse
     */
    public QueryAdvancedContractVersionResponse queryAdvancedContractVersionWithOptions(QueryAdvancedContractVersionRequest request, QueryAdvancedContractVersionHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.extension)) {
            body.put("extension", request.extension);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "QueryAdvancedContractVersion"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/versions/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryAdvancedContractVersionResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>e签宝查询智能合同版本接口</p>
     * 
     * @param request QueryAdvancedContractVersionRequest
     * @return QueryAdvancedContractVersionResponse
     */
    public QueryAdvancedContractVersionResponse queryAdvancedContractVersion(QueryAdvancedContractVersionRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryAdvancedContractVersionHeaders headers = new QueryAdvancedContractVersionHeaders();
        return this.queryAdvancedContractVersionWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询合同比对结果</p>
     * 
     * @param request QueryContractAppsCompareResultRequest
     * @param headers QueryContractAppsCompareResultHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryContractAppsCompareResultResponse
     */
    public QueryContractAppsCompareResultResponse queryContractAppsCompareResultWithOptions(QueryContractAppsCompareResultRequest request, QueryContractAppsCompareResultHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.compareTaskId)) {
            body.put("compareTaskId", request.compareTaskId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            body.put("unionId", request.unionId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "QueryContractAppsCompareResult"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/apps/comparisonResults/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryContractAppsCompareResultResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询合同比对结果</p>
     * 
     * @param request QueryContractAppsCompareResultRequest
     * @return QueryContractAppsCompareResultResponse
     */
    public QueryContractAppsCompareResultResponse queryContractAppsCompareResult(QueryContractAppsCompareResultRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryContractAppsCompareResultHeaders headers = new QueryContractAppsCompareResultHeaders();
        return this.queryContractAppsCompareResultWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询合同提取结果</p>
     * 
     * @param request QueryContractAppsExtractResultRequest
     * @param headers QueryContractAppsExtractResultHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryContractAppsExtractResultResponse
     */
    public QueryContractAppsExtractResultResponse queryContractAppsExtractResultWithOptions(QueryContractAppsExtractResultRequest request, QueryContractAppsExtractResultHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.extractTaskId)) {
            body.put("extractTaskId", request.extractTaskId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            body.put("unionId", request.unionId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "QueryContractAppsExtractResult"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/apps/extractResults/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryContractAppsExtractResultResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询合同提取结果</p>
     * 
     * @param request QueryContractAppsExtractResultRequest
     * @return QueryContractAppsExtractResultResponse
     */
    public QueryContractAppsExtractResultResponse queryContractAppsExtractResult(QueryContractAppsExtractResultRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryContractAppsExtractResultHeaders headers = new QueryContractAppsExtractResultHeaders();
        return this.queryContractAppsExtractResultWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询合同审查结果</p>
     * 
     * @param request QueryContractAppsReviewResultRequest
     * @param headers QueryContractAppsReviewResultHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryContractAppsReviewResultResponse
     */
    public QueryContractAppsReviewResultResponse queryContractAppsReviewResultWithOptions(QueryContractAppsReviewResultRequest request, QueryContractAppsReviewResultHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.reviewTaskId)) {
            body.put("reviewTaskId", request.reviewTaskId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            body.put("unionId", request.unionId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "QueryContractAppsReviewResult"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/apps/reviewResults/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryContractAppsReviewResultResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询合同审查结果</p>
     * 
     * @param request QueryContractAppsReviewResultRequest
     * @return QueryContractAppsReviewResultResponse
     */
    public QueryContractAppsReviewResultResponse queryContractAppsReviewResult(QueryContractAppsReviewResultRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryContractAppsReviewResultHeaders headers = new QueryContractAppsReviewResultHeaders();
        return this.queryContractAppsReviewResultWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询合同条款抽取结果</p>
     * 
     * @param request QueryContractAppsTermsExtractResultRequest
     * @param headers QueryContractAppsTermsExtractResultHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryContractAppsTermsExtractResultResponse
     */
    public QueryContractAppsTermsExtractResultResponse queryContractAppsTermsExtractResultWithOptions(QueryContractAppsTermsExtractResultRequest request, QueryContractAppsTermsExtractResultHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.extractTaskId)) {
            body.put("extractTaskId", request.extractTaskId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            body.put("unionId", request.unionId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "QueryContractAppsTermsExtractResult"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/apps/termsExtractResults/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryContractAppsTermsExtractResultResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询合同条款抽取结果</p>
     * 
     * @param request QueryContractAppsTermsExtractResultRequest
     * @return QueryContractAppsTermsExtractResultResponse
     */
    public QueryContractAppsTermsExtractResultResponse queryContractAppsTermsExtractResult(QueryContractAppsTermsExtractResultRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryContractAppsTermsExtractResultHeaders headers = new QueryContractAppsTermsExtractResultHeaders();
        return this.queryContractAppsTermsExtractResultWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询合同比对任务列表</p>
     * 
     * @param request QueryContractCompareListRequest
     * @param headers QueryContractCompareListHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryContractCompareListResponse
     */
    public QueryContractCompareListResponse queryContractCompareListWithOptions(QueryContractCompareListRequest request, QueryContractCompareListHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.endTime)) {
            body.put("endTime", request.endTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.pageNum)) {
            body.put("pageNum", request.pageNum);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.pageSize)) {
            body.put("pageSize", request.pageSize);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.startTime)) {
            body.put("startTime", request.startTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.status)) {
            body.put("status", request.status);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            body.put("unionId", request.unionId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "QueryContractCompareList"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/comparisonResults/queryList"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryContractCompareListResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询合同比对任务列表</p>
     * 
     * @param request QueryContractCompareListRequest
     * @return QueryContractCompareListResponse
     */
    public QueryContractCompareListResponse queryContractCompareList(QueryContractCompareListRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryContractCompareListHeaders headers = new QueryContractCompareListHeaders();
        return this.queryContractCompareListWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询合同比对结果</p>
     * 
     * @param request QueryContractCompareResultRequest
     * @param headers QueryContractCompareResultHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryContractCompareResultResponse
     */
    public QueryContractCompareResultResponse queryContractCompareResultWithOptions(QueryContractCompareResultRequest request, QueryContractCompareResultHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.compareTaskId)) {
            body.put("compareTaskId", request.compareTaskId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "QueryContractCompareResult"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/comparisonResults/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryContractCompareResultResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询合同比对结果</p>
     * 
     * @param request QueryContractCompareResultRequest
     * @return QueryContractCompareResultResponse
     */
    public QueryContractCompareResultResponse queryContractCompareResult(QueryContractCompareResultRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryContractCompareResultHeaders headers = new QueryContractCompareResultHeaders();
        return this.queryContractCompareResultWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询合同提取结果</p>
     * 
     * @param request QueryContractExtractResultRequest
     * @param headers QueryContractExtractResultHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryContractExtractResultResponse
     */
    public QueryContractExtractResultResponse queryContractExtractResultWithOptions(QueryContractExtractResultRequest request, QueryContractExtractResultHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.extractTaskId)) {
            body.put("extractTaskId", request.extractTaskId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "QueryContractExtractResult"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/extractResults/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryContractExtractResultResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询合同提取结果</p>
     * 
     * @param request QueryContractExtractResultRequest
     * @return QueryContractExtractResultResponse
     */
    public QueryContractExtractResultResponse queryContractExtractResult(QueryContractExtractResultRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryContractExtractResultHeaders headers = new QueryContractExtractResultHeaders();
        return this.queryContractExtractResultWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询合同审查结果</p>
     * 
     * @param request QueryContractReviewResultRequest
     * @param headers QueryContractReviewResultHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryContractReviewResultResponse
     */
    public QueryContractReviewResultResponse queryContractReviewResultWithOptions(QueryContractReviewResultRequest request, QueryContractReviewResultHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.reviewTaskId)) {
            body.put("reviewTaskId", request.reviewTaskId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "QueryContractReviewResult"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/reviewResults/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryContractReviewResultResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询合同审查结果</p>
     * 
     * @param request QueryContractReviewResultRequest
     * @return QueryContractReviewResultResponse
     */
    public QueryContractReviewResultResponse queryContractReviewResult(QueryContractReviewResultRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryContractReviewResultHeaders headers = new QueryContractReviewResultHeaders();
        return this.queryContractReviewResultWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询合同电子签相关信息</p>
     * 
     * @param request QueryContractSignInfoRequest
     * @param headers QueryContractSignInfoHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryContractSignInfoResponse
     */
    public QueryContractSignInfoResponse queryContractSignInfoWithOptions(QueryContractSignInfoRequest request, QueryContractSignInfoHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.contractBizId)) {
            query.put("contractBizId", request.contractBizId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            query.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.staffId)) {
            query.put("staffId", request.staffId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "QueryContractSignInfo"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/queryContractSignInfo"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryContractSignInfoResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询合同电子签相关信息</p>
     * 
     * @param request QueryContractSignInfoRequest
     * @return QueryContractSignInfoResponse
     */
    public QueryContractSignInfoResponse queryContractSignInfo(QueryContractSignInfoRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryContractSignInfoHeaders headers = new QueryContractSignInfoHeaders();
        return this.queryContractSignInfoWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询文件合成结果 </p>
     * 
     * @param request QueryFileProcessResultRequest
     * @param headers QueryFileProcessResultHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryFileProcessResultResponse
     */
    public QueryFileProcessResultResponse queryFileProcessResultWithOptions(QueryFileProcessResultRequest request, QueryFileProcessResultHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.renderTaskId)) {
            body.put("renderTaskId", request.renderTaskId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "QueryFileProcessResult"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/template/file/queryResult"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryFileProcessResultResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询文件合成结果 </p>
     * 
     * @param request QueryFileProcessResultRequest
     * @return QueryFileProcessResultResponse
     */
    public QueryFileProcessResultResponse queryFileProcessResult(QueryFileProcessResultRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryFileProcessResultHeaders headers = new QueryFileProcessResultHeaders();
        return this.queryFileProcessResultWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询签署流程详情</p>
     * 
     * @param request QuerySignFlowDetailRequest
     * @param headers QuerySignFlowDetailHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QuerySignFlowDetailResponse
     */
    public QuerySignFlowDetailResponse querySignFlowDetailWithOptions(QuerySignFlowDetailRequest request, QuerySignFlowDetailHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizFlowId)) {
            body.put("bizFlowId", request.bizFlowId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signFlowId)) {
            body.put("signFlowId", request.signFlowId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "QuerySignFlowDetail"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/dingEsign/signFlow/detail"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QuerySignFlowDetailResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询签署流程详情</p>
     * 
     * @param request QuerySignFlowDetailRequest
     * @return QuerySignFlowDetailResponse
     */
    public QuerySignFlowDetailResponse querySignFlowDetail(QuerySignFlowDetailRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QuerySignFlowDetailHeaders headers = new QuerySignFlowDetailHeaders();
        return this.querySignFlowDetailWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询签署任务</p>
     * 
     * @param request QuerySignTaskRequest
     * @param headers QuerySignTaskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QuerySignTaskResponse
     */
    public QuerySignTaskResponse querySignTaskWithOptions(QuerySignTaskRequest request, QuerySignTaskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizFlowId)) {
            body.put("bizFlowId", request.bizFlowId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signFlowId)) {
            body.put("signFlowId", request.signFlowId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "QuerySignTask"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/dingEsign/signTask/detail"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QuerySignTaskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询签署任务</p>
     * 
     * @param request QuerySignTaskRequest
     * @return QuerySignTaskResponse
     */
    public QuerySignTaskResponse querySignTask(QuerySignTaskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QuerySignTaskHeaders headers = new QuerySignTaskHeaders();
        return this.querySignTaskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>相对方企业风险查询</p>
     * 
     * @param request QuerySubjectPublicRiskRequest
     * @param headers map
     * @param runtime runtime options for this request RuntimeOptions
     * @return QuerySubjectPublicRiskResponse
     */
    public QuerySubjectPublicRiskResponse querySubjectPublicRiskWithOptions(QuerySubjectPublicRiskRequest request, java.util.Map<String, String> headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizId)) {
            query.put("bizId", request.bizId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.companyId)) {
            query.put("companyId", request.companyId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contractAmount)) {
            query.put("contractAmount", request.contractAmount);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contractType)) {
            query.put("contractType", request.contractType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            query.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.creditCode)) {
            query.put("creditCode", request.creditCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.from)) {
            query.put("from", request.from);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.registrationNumber)) {
            query.put("registrationNumber", request.registrationNumber);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.staffId)) {
            query.put("staffId", request.staffId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.subjectName)) {
            query.put("subjectName", request.subjectName);
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", headers),
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "QuerySubjectPublicRisk"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/subjects/risks/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "Anonymous"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QuerySubjectPublicRiskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>相对方企业风险查询</p>
     * 
     * @param request QuerySubjectPublicRiskRequest
     * @return QuerySubjectPublicRiskResponse
     */
    public QuerySubjectPublicRiskResponse querySubjectPublicRisk(QuerySubjectPublicRiskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        java.util.Map<String, String> headers = new java.util.HashMap<>();
        return this.querySubjectPublicRiskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询电子签模板详情</p>
     * 
     * @param request QueryTemplateDetailRequest
     * @param headers QueryTemplateDetailHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryTemplateDetailResponse
     */
    public QueryTemplateDetailResponse queryTemplateDetailWithOptions(QueryTemplateDetailRequest request, QueryTemplateDetailHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.templateId)) {
            body.put("templateId", request.templateId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.userId)) {
            body.put("userId", request.userId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "QueryTemplateDetail"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/dingEsign/templates/detail"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryTemplateDetailResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询电子签模板详情</p>
     * 
     * @param request QueryTemplateDetailRequest
     * @return QueryTemplateDetailResponse
     */
    public QueryTemplateDetailResponse queryTemplateDetail(QueryTemplateDetailRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryTemplateDetailHeaders headers = new QueryTemplateDetailHeaders();
        return this.queryTemplateDetailWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询电子签模板列表</p>
     * 
     * @param request QueryTemplatesRequest
     * @param headers QueryTemplatesHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryTemplatesResponse
     */
    public QueryTemplatesResponse queryTemplatesWithOptions(QueryTemplatesRequest request, QueryTemplatesHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.companyId)) {
            body.put("companyId", request.companyId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.companyName)) {
            body.put("companyName", request.companyName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.pageNumber)) {
            body.put("pageNumber", request.pageNumber);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.pageSize)) {
            body.put("pageSize", request.pageSize);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.userId)) {
            body.put("userId", request.userId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "QueryTemplates"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/dingEsign/templates/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryTemplatesResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询电子签模板列表</p>
     * 
     * @param request QueryTemplatesRequest
     * @return QueryTemplatesResponse
     */
    public QueryTemplatesResponse queryTemplates(QueryTemplatesRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryTemplatesHeaders headers = new QueryTemplatesHeaders();
        return this.queryTemplatesWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询文件关键字位置</p>
     * 
     * @param request SearchFileKeywordPositionsRequest
     * @param headers SearchFileKeywordPositionsHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SearchFileKeywordPositionsResponse
     */
    public SearchFileKeywordPositionsResponse searchFileKeywordPositionsWithOptions(SearchFileKeywordPositionsRequest request, SearchFileKeywordPositionsHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.fileId)) {
            body.put("fileId", request.fileId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fileName)) {
            body.put("fileName", request.fileName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fileSize)) {
            body.put("fileSize", request.fileSize);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fileType)) {
            body.put("fileType", request.fileType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.keyword)) {
            body.put("keyword", request.keyword);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.requestId)) {
            body.put("requestId", request.requestId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.spaceId)) {
            body.put("spaceId", request.spaceId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.userId)) {
            body.put("userId", request.userId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "SearchFileKeywordPositions"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/dingEsign/files/keywordPositions"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SearchFileKeywordPositionsResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询文件关键字位置</p>
     * 
     * @param request SearchFileKeywordPositionsRequest
     * @return SearchFileKeywordPositionsResponse
     */
    public SearchFileKeywordPositionsResponse searchFileKeywordPositions(SearchFileKeywordPositionsRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SearchFileKeywordPositionsHeaders headers = new SearchFileKeywordPositionsHeaders();
        return this.searchFileKeywordPositionsWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>发送合同相关卡片</p>
     * 
     * @param request SendContractCardRequest
     * @param headers SendContractCardHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SendContractCardResponse
     */
    public SendContractCardResponse sendContractCardWithOptions(SendContractCardRequest request, SendContractCardHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.cardType)) {
            body.put("cardType", request.cardType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contractInfo)) {
            body.put("contractInfo", request.contractInfo);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.extension)) {
            body.put("extension", request.extension);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.processInstanceId)) {
            body.put("processInstanceId", request.processInstanceId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.receiveGroups)) {
            body.put("receiveGroups", request.receiveGroups);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.receivers)) {
            body.put("receivers", request.receivers);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sender)) {
            body.put("sender", request.sender);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.syncSingleChat)) {
            body.put("syncSingleChat", request.syncSingleChat);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "SendContractCard"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/cards/send"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SendContractCardResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>发送合同相关卡片</p>
     * 
     * @param request SendContractCardRequest
     * @return SendContractCardResponse
     */
    public SendContractCardResponse sendContractCard(SendContractCardRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SendContractCardHeaders headers = new SendContractCardHeaders();
        return this.sendContractCardWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>同步签署事件</p>
     * 
     * @param tmpReq SyncSignEventRequest
     * @param headers SyncSignEventHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SyncSignEventResponse
     */
    public SyncSignEventResponse syncSignEventWithOptions(SyncSignEventRequest tmpReq, SyncSignEventHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(tmpReq);
        SyncSignEventShrinkRequest request = new SyncSignEventShrinkRequest();
        com.aliyun.openapiutil.Client.convert(tmpReq, request);
        if (!com.aliyun.teautil.Common.isUnset(tmpReq.extInfo)) {
            request.extInfoShrink = com.aliyun.openapiutil.Client.arrayToStringWithSpecifiedStyle(tmpReq.extInfo, "extInfo", "json");
        }

        if (!com.aliyun.teautil.Common.isUnset(tmpReq.sealType)) {
            request.sealTypeShrink = com.aliyun.openapiutil.Client.arrayToStringWithSpecifiedStyle(tmpReq.sealType, "sealType", "json");
        }

        if (!com.aliyun.teautil.Common.isUnset(tmpReq.signFileList)) {
            request.signFileListShrink = com.aliyun.openapiutil.Client.arrayToStringWithSpecifiedStyle(tmpReq.signFileList, "signFileList", "json");
        }

        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.contractBizId)) {
            query.put("contractBizId", request.contractBizId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            query.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.extInfoShrink)) {
            query.put("extInfo", request.extInfoShrink);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sealTypeShrink)) {
            query.put("sealType", request.sealTypeShrink);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signDate)) {
            query.put("signDate", request.signDate);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signFileListShrink)) {
            query.put("signFileList", request.signFileListShrink);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.staffId)) {
            query.put("staffId", request.staffId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "SyncSignEvent"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/syncSignEvent"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SyncSignEventResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>同步签署事件</p>
     * 
     * @param request SyncSignEventRequest
     * @return SyncSignEventResponse
     */
    public SyncSignEventResponse syncSignEvent(SyncSignEventRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SyncSignEventHeaders headers = new SyncSignEventHeaders();
        return this.syncSignEventWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>修改更新审查清单里的自定义规则</p>
     * 
     * @param request UpdateChecklistRuleRequest
     * @param headers UpdateChecklistRuleHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdateChecklistRuleResponse
     */
    public UpdateChecklistRuleResponse updateChecklistRuleWithOptions(String checklistId, String ruleId, UpdateChecklistRuleRequest request, UpdateChecklistRuleHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corp_id", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.description)) {
            body.put("description", request.description);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.name)) {
            body.put("name", request.name);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.riskLevel)) {
            body.put("risk_level", request.riskLevel);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.standpoint)) {
            body.put("standpoint", request.standpoint);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "UpdateChecklistRule"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/api/review-rules/checklists/" + checklistId + "/rules/" + ruleId + ""),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdateChecklistRuleResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>修改更新审查清单里的自定义规则</p>
     * 
     * @param request UpdateChecklistRuleRequest
     * @return UpdateChecklistRuleResponse
     */
    public UpdateChecklistRuleResponse updateChecklistRule(String checklistId, String ruleId, UpdateChecklistRuleRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdateChecklistRuleHeaders headers = new UpdateChecklistRuleHeaders();
        return this.updateChecklistRuleWithOptions(checklistId, ruleId, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>更新修改自定义审查清单</p>
     * 
     * @param tmpReq UpdateReviewChecklistRequest
     * @param headers UpdateReviewChecklistHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdateReviewChecklistResponse
     */
    public UpdateReviewChecklistResponse updateReviewChecklistWithOptions(String checklistId, UpdateReviewChecklistRequest tmpReq, UpdateReviewChecklistHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(tmpReq);
        UpdateReviewChecklistShrinkRequest request = new UpdateReviewChecklistShrinkRequest();
        com.aliyun.openapiutil.Client.convert(tmpReq, request);
        if (!com.aliyun.teautil.Common.isUnset(tmpReq.rules)) {
            request.rulesShrink = com.aliyun.openapiutil.Client.arrayToStringWithSpecifiedStyle(tmpReq.rules, "rules", "json");
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corp_id", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.name)) {
            body.put("name", request.name);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.rulesShrink)) {
            body.put("rules", request.rulesShrink);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "UpdateReviewChecklist"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/api/review-rules/checklists/" + checklistId + ""),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdateReviewChecklistResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>更新修改自定义审查清单</p>
     * 
     * @param request UpdateReviewChecklistRequest
     * @return UpdateReviewChecklistResponse
     */
    public UpdateReviewChecklistResponse updateReviewChecklist(String checklistId, UpdateReviewChecklistRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdateReviewChecklistHeaders headers = new UpdateReviewChecklistHeaders();
        return this.updateReviewChecklistWithOptions(checklistId, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>用户上传合同文件，发起解析</p>
     * 
     * @param request UploadContractReviewByUrlRequest
     * @param headers UploadContractReviewByUrlHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UploadContractReviewByUrlResponse
     */
    public UploadContractReviewByUrlResponse uploadContractReviewByUrlWithOptions(UploadContractReviewByUrlRequest request, UploadContractReviewByUrlHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.fileUrl)) {
            body.put("file_url", request.fileUrl);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.filename)) {
            body.put("filename", request.filename);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sessionId)) {
            body.put("session_id", request.sessionId);
        }

        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "UploadContractReviewByUrl"),
            new TeaPair("version", "contract_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/contract/api/review/upload-by-url"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UploadContractReviewByUrlResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>用户上传合同文件，发起解析</p>
     * 
     * @param request UploadContractReviewByUrlRequest
     * @return UploadContractReviewByUrlResponse
     */
    public UploadContractReviewByUrlResponse uploadContractReviewByUrl(UploadContractReviewByUrlRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UploadContractReviewByUrlHeaders headers = new UploadContractReviewByUrlHeaders();
        return this.uploadContractReviewByUrlWithOptions(request, headers, runtime);
    }
}
