// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0;

import com.aliyun.tea.*;
import com.aliyun.dingtalkminutes_1_0.models.*;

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
     * <p>搜索企业内听记</p>
     * 
     * @param request AdminSearchMinutesRequest
     * @param headers AdminSearchMinutesHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return AdminSearchMinutesResponse
     */
    public AdminSearchMinutesResponse adminSearchMinutesWithOptions(AdminSearchMinutesRequest request, AdminSearchMinutesHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.creatorUnionIds)) {
            body.put("creatorUnionIds", request.creatorUnionIds);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.endTime)) {
            body.put("endTime", request.endTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            body.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.pageSize)) {
            body.put("pageSize", request.pageSize);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.query)) {
            body.put("query", request.query);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.searchType)) {
            body.put("searchType", request.searchType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.startTime)) {
            body.put("startTime", request.startTime);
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
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query)),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "AdminSearchMinutes"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/adminSearch"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new AdminSearchMinutesResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>搜索企业内听记</p>
     * 
     * @param request AdminSearchMinutesRequest
     * @return AdminSearchMinutesResponse
     */
    public AdminSearchMinutesResponse adminSearchMinutes(AdminSearchMinutesRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        AdminSearchMinutesHeaders headers = new AdminSearchMinutesHeaders();
        return this.adminSearchMinutesWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>批量获取闪记详情</p>
     * 
     * @param request BatchGetMinutesDetailsRequest
     * @param headers BatchGetMinutesDetailsHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return BatchGetMinutesDetailsResponse
     */
    public BatchGetMinutesDetailsResponse batchGetMinutesDetailsWithOptions(BatchGetMinutesDetailsRequest request, BatchGetMinutesDetailsHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.taskUuids)) {
            body.put("taskUuids", request.taskUuids);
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
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query)),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "BatchGetMinutesDetails"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/details/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new BatchGetMinutesDetailsResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>批量获取闪记详情</p>
     * 
     * @param request BatchGetMinutesDetailsRequest
     * @return BatchGetMinutesDetailsResponse
     */
    public BatchGetMinutesDetailsResponse batchGetMinutesDetails(BatchGetMinutesDetailsRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        BatchGetMinutesDetailsHeaders headers = new BatchGetMinutesDetailsHeaders();
        return this.batchGetMinutesDetailsWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>批量查询声纹配置信息</p>
     * 
     * @param request BatchGetVoicePrintIdentifyConfigRequest
     * @param headers BatchGetVoicePrintIdentifyConfigHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return BatchGetVoicePrintIdentifyConfigResponse
     */
    public BatchGetVoicePrintIdentifyConfigResponse batchGetVoicePrintIdentifyConfigWithOptions(BatchGetVoicePrintIdentifyConfigRequest request, BatchGetVoicePrintIdentifyConfigHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.items)) {
            body.put("items", request.items);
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
            new TeaPair("action", "BatchGetVoicePrintIdentifyConfig"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/voicePrint/configs/batchGet"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new BatchGetVoicePrintIdentifyConfigResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>批量查询声纹配置信息</p>
     * 
     * @param request BatchGetVoicePrintIdentifyConfigRequest
     * @return BatchGetVoicePrintIdentifyConfigResponse
     */
    public BatchGetVoicePrintIdentifyConfigResponse batchGetVoicePrintIdentifyConfig(BatchGetVoicePrintIdentifyConfigRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        BatchGetVoicePrintIdentifyConfigHeaders headers = new BatchGetVoicePrintIdentifyConfigHeaders();
        return this.batchGetVoicePrintIdentifyConfigWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>批量设置声纹开关状态</p>
     * 
     * @param request BatchToggleVoicePrintSwitchStatusRequest
     * @param headers BatchToggleVoicePrintSwitchStatusHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return BatchToggleVoicePrintSwitchStatusResponse
     */
    public BatchToggleVoicePrintSwitchStatusResponse batchToggleVoicePrintSwitchStatusWithOptions(BatchToggleVoicePrintSwitchStatusRequest request, BatchToggleVoicePrintSwitchStatusHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.items)) {
            body.put("items", request.items);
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
            new TeaPair("action", "BatchToggleVoicePrintSwitchStatus"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/voicePrint/switches/batchToggle"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new BatchToggleVoicePrintSwitchStatusResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>批量设置声纹开关状态</p>
     * 
     * @param request BatchToggleVoicePrintSwitchStatusRequest
     * @return BatchToggleVoicePrintSwitchStatusResponse
     */
    public BatchToggleVoicePrintSwitchStatusResponse batchToggleVoicePrintSwitchStatus(BatchToggleVoicePrintSwitchStatusRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        BatchToggleVoicePrintSwitchStatusHeaders headers = new BatchToggleVoicePrintSwitchStatusHeaders();
        return this.batchToggleVoicePrintSwitchStatusWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>从上传的媒体文件创建闪记</p>
     * 
     * @param request CreateMinutesByUploadFileRequest
     * @param headers CreateMinutesByUploadFileHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateMinutesByUploadFileResponse
     */
    public CreateMinutesByUploadFileResponse createMinutesByUploadFileWithOptions(CreateMinutesByUploadFileRequest request, CreateMinutesByUploadFileHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizId)) {
            body.put("bizId", request.bizId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.creatorId)) {
            body.put("creatorId", request.creatorId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.customPrompt)) {
            body.put("customPrompt", request.customPrompt);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.enablePushCard)) {
            body.put("enablePushCard", request.enablePushCard);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.hiddenMinutes)) {
            body.put("hiddenMinutes", request.hiddenMinutes);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.mediaFileUrl)) {
            body.put("mediaFileUrl", request.mediaFileUrl);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.mediaType)) {
            body.put("mediaType", request.mediaType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.summaryTemplateId)) {
            body.put("summaryTemplateId", request.summaryTemplateId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.summaryTemplateType)) {
            body.put("summaryTemplateType", request.summaryTemplateType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.title)) {
            body.put("title", request.title);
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
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query)),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "CreateMinutesByUploadFile"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/createMinutesByUploadFile"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateMinutesByUploadFileResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>从上传的媒体文件创建闪记</p>
     * 
     * @param request CreateMinutesByUploadFileRequest
     * @return CreateMinutesByUploadFileResponse
     */
    public CreateMinutesByUploadFileResponse createMinutesByUploadFile(CreateMinutesByUploadFileRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateMinutesByUploadFileHeaders headers = new CreateMinutesByUploadFileHeaders();
        return this.createMinutesByUploadFileWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>创建DingTalkA1小助理分析</p>
     * 
     * @param request CreateSmartDeviceAiSummaryRequest
     * @param headers CreateSmartDeviceAiSummaryHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateSmartDeviceAiSummaryResponse
     */
    public CreateSmartDeviceAiSummaryResponse createSmartDeviceAiSummaryWithOptions(CreateSmartDeviceAiSummaryRequest request, CreateSmartDeviceAiSummaryHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.agentId)) {
            body.put("agentId", request.agentId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.instanceId)) {
            body.put("instanceId", request.instanceId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.isvContext)) {
            body.put("isvContext", request.isvContext);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.openFileId)) {
            body.put("openFileId", request.openFileId);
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
            new TeaPair("action", "CreateSmartDeviceAiSummary"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/smartdevice/aisummary/create"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateSmartDeviceAiSummaryResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>创建DingTalkA1小助理分析</p>
     * 
     * @param request CreateSmartDeviceAiSummaryRequest
     * @return CreateSmartDeviceAiSummaryResponse
     */
    public CreateSmartDeviceAiSummaryResponse createSmartDeviceAiSummary(CreateSmartDeviceAiSummaryRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateSmartDeviceAiSummaryHeaders headers = new CreateSmartDeviceAiSummaryHeaders();
        return this.createSmartDeviceAiSummaryWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>删除闪记</p>
     * 
     * @param request DeleteMinutesRequest
     * @param headers DeleteMinutesHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return DeleteMinutesResponse
     */
    public DeleteMinutesResponse deleteMinutesWithOptions(String taskUuid, DeleteMinutesRequest request, DeleteMinutesHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "DeleteMinutes"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/tasks/" + taskUuid + ""),
            new TeaPair("method", "DELETE"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new DeleteMinutesResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>删除闪记</p>
     * 
     * @param request DeleteMinutesRequest
     * @return DeleteMinutesResponse
     */
    public DeleteMinutesResponse deleteMinutes(String taskUuid, DeleteMinutesRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        DeleteMinutesHeaders headers = new DeleteMinutesHeaders();
        return this.deleteMinutesWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>删除听记音视频文件释放存储空间</p>
     * 
     * @param request DeleteMinutesMediaRequest
     * @param headers DeleteMinutesMediaHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return DeleteMinutesMediaResponse
     */
    public DeleteMinutesMediaResponse deleteMinutesMediaWithOptions(DeleteMinutesMediaRequest request, DeleteMinutesMediaHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.taskUuid)) {
            query.put("taskUuid", request.taskUuid);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "DeleteMinutesMedia"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/deleteMedia"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new DeleteMinutesMediaResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>删除听记音视频文件释放存储空间</p>
     * 
     * @param request DeleteMinutesMediaRequest
     * @return DeleteMinutesMediaResponse
     */
    public DeleteMinutesMediaResponse deleteMinutesMedia(DeleteMinutesMediaRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        DeleteMinutesMediaHeaders headers = new DeleteMinutesMediaHeaders();
        return this.deleteMinutesMediaWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>结束听记</p>
     * 
     * @param request EndMinutesRequest
     * @param headers EndMinutesHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return EndMinutesResponse
     */
    public EndMinutesResponse endMinutesWithOptions(String taskUuid, EndMinutesRequest request, EndMinutesHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "EndMinutes"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/tasks/" + taskUuid + "/end"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new EndMinutesResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>结束听记</p>
     * 
     * @param request EndMinutesRequest
     * @return EndMinutesResponse
     */
    public EndMinutesResponse endMinutes(String taskUuid, EndMinutesRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        EndMinutesHeaders headers = new EndMinutesHeaders();
        return this.endMinutesWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>导出闪记任务结果</p>
     * 
     * @param request ExportMinutesTaskResultRequest
     * @param headers ExportMinutesTaskResultHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ExportMinutesTaskResultResponse
     */
    public ExportMinutesTaskResultResponse exportMinutesTaskResultWithOptions(ExportMinutesTaskResultRequest request, ExportMinutesTaskResultHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.expireTime)) {
            body.put("expireTime", request.expireTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.summaryExportSetting)) {
            body.put("summaryExportSetting", request.summaryExportSetting);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.taskType)) {
            body.put("taskType", request.taskType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.taskUuid)) {
            body.put("taskUuid", request.taskUuid);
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
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query)),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "ExportMinutesTaskResult"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/minutesTask/export"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ExportMinutesTaskResultResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>导出闪记任务结果</p>
     * 
     * @param request ExportMinutesTaskResultRequest
     * @return ExportMinutesTaskResultResponse
     */
    public ExportMinutesTaskResultResponse exportMinutesTaskResult(ExportMinutesTaskResultRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ExportMinutesTaskResultHeaders headers = new ExportMinutesTaskResultHeaders();
        return this.exportMinutesTaskResultWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>生成摘要</p>
     * 
     * @param request GenerateSummaryRequest
     * @param headers GenerateSummaryHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GenerateSummaryResponse
     */
    public GenerateSummaryResponse generateSummaryWithOptions(String taskUuid, GenerateSummaryRequest request, GenerateSummaryHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.asyncGenerate)) {
            body.put("asyncGenerate", request.asyncGenerate);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.diyTemplateVersion)) {
            body.put("diyTemplateVersion", request.diyTemplateVersion);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.summaryTemplateId)) {
            body.put("summaryTemplateId", request.summaryTemplateId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.summaryTemplateType)) {
            body.put("summaryTemplateType", request.summaryTemplateType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.userContext)) {
            body.put("userContext", request.userContext);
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
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query)),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "GenerateSummary"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/tasks/" + taskUuid + "/summary"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GenerateSummaryResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>生成摘要</p>
     * 
     * @param request GenerateSummaryRequest
     * @return GenerateSummaryResponse
     */
    public GenerateSummaryResponse generateSummary(String taskUuid, GenerateSummaryRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GenerateSummaryHeaders headers = new GenerateSummaryHeaders();
        return this.generateSummaryWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询听记笔记内容</p>
     * 
     * @param request ListMinutesAttachmentsRequest
     * @param headers ListMinutesAttachmentsHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ListMinutesAttachmentsResponse
     */
    public ListMinutesAttachmentsResponse listMinutesAttachmentsWithOptions(String taskUuid, ListMinutesAttachmentsRequest request, ListMinutesAttachmentsHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.contentType)) {
            query.put("contentType", request.contentType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.direction)) {
            query.put("direction", request.direction);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.type)) {
            query.put("type", request.type);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "ListMinutesAttachments"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/" + taskUuid + "/attachments"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ListMinutesAttachmentsResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询听记笔记内容</p>
     * 
     * @param request ListMinutesAttachmentsRequest
     * @return ListMinutesAttachmentsResponse
     */
    public ListMinutesAttachmentsResponse listMinutesAttachments(String taskUuid, ListMinutesAttachmentsRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ListMinutesAttachmentsHeaders headers = new ListMinutesAttachmentsHeaders();
        return this.listMinutesAttachmentsWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询听记协作者列表</p>
     * 
     * @param request ListMinutesCollaboratorsRequest
     * @param headers ListMinutesCollaboratorsHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ListMinutesCollaboratorsResponse
     */
    public ListMinutesCollaboratorsResponse listMinutesCollaboratorsWithOptions(String taskUuid, ListMinutesCollaboratorsRequest request, ListMinutesCollaboratorsHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "ListMinutesCollaborators"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/" + taskUuid + "/collaborators"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ListMinutesCollaboratorsResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询听记协作者列表</p>
     * 
     * @param request ListMinutesCollaboratorsRequest
     * @return ListMinutesCollaboratorsResponse
     */
    public ListMinutesCollaboratorsResponse listMinutesCollaborators(String taskUuid, ListMinutesCollaboratorsRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ListMinutesCollaboratorsHeaders headers = new ListMinutesCollaboratorsHeaders();
        return this.listMinutesCollaboratorsWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>移动临时存储听记到正式存储</p>
     * 
     * @param request MoveOutTempStorageRequest
     * @param headers MoveOutTempStorageHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return MoveOutTempStorageResponse
     */
    public MoveOutTempStorageResponse moveOutTempStorageWithOptions(MoveOutTempStorageRequest request, MoveOutTempStorageHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.taskUuid)) {
            query.put("taskUuid", request.taskUuid);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "MoveOutTempStorage"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/moveOutTempStorage"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new MoveOutTempStorageResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>移动临时存储听记到正式存储</p>
     * 
     * @param request MoveOutTempStorageRequest
     * @return MoveOutTempStorageResponse
     */
    public MoveOutTempStorageResponse moveOutTempStorage(MoveOutTempStorageRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        MoveOutTempStorageHeaders headers = new MoveOutTempStorageHeaders();
        return this.moveOutTempStorageWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询闪记摘要</p>
     * 
     * @param request OpenQueryMinutesSummaryRequest
     * @param headers OpenQueryMinutesSummaryHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return OpenQueryMinutesSummaryResponse
     */
    public OpenQueryMinutesSummaryResponse openQueryMinutesSummaryWithOptions(OpenQueryMinutesSummaryRequest request, OpenQueryMinutesSummaryHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.taskUuid)) {
            query.put("taskUuid", request.taskUuid);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "OpenQueryMinutesSummary"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/queryMinutesSummary"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new OpenQueryMinutesSummaryResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询闪记摘要</p>
     * 
     * @param request OpenQueryMinutesSummaryRequest
     * @return OpenQueryMinutesSummaryResponse
     */
    public OpenQueryMinutesSummaryResponse openQueryMinutesSummary(OpenQueryMinutesSummaryRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        OpenQueryMinutesSummaryHeaders headers = new OpenQueryMinutesSummaryHeaders();
        return this.openQueryMinutesSummaryWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询闪会、文档等来源的闪记列表</p>
     * 
     * @param request QueryBizMinutesRequest
     * @param headers QueryBizMinutesHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryBizMinutesResponse
     */
    public QueryBizMinutesResponse queryBizMinutesWithOptions(QueryBizMinutesRequest request, QueryBizMinutesHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizId)) {
            query.put("bizId", request.bizId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.bizType)) {
            query.put("bizType", request.bizType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "QueryBizMinutes"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/queryBizMinutes"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryBizMinutesResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询闪会、文档等来源的闪记列表</p>
     * 
     * @param request QueryBizMinutesRequest
     * @return QueryBizMinutesResponse
     */
    public QueryBizMinutesResponse queryBizMinutes(QueryBizMinutesRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryBizMinutesHeaders headers = new QueryBizMinutesHeaders();
        return this.queryBizMinutesWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询自己创建的闪记列表</p>
     * 
     * @param request QueryCreateMinutesListRequest
     * @param headers QueryCreateMinutesListHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryCreateMinutesListResponse
     */
    public QueryCreateMinutesListResponse queryCreateMinutesListWithOptions(QueryCreateMinutesListRequest request, QueryCreateMinutesListHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.gmtCreateEnd)) {
            query.put("gmtCreateEnd", request.gmtCreateEnd);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.gmtCreateStart)) {
            query.put("gmtCreateStart", request.gmtCreateStart);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "QueryCreateMinutesList"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/createLists"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryCreateMinutesListResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询自己创建的闪记列表</p>
     * 
     * @param request QueryCreateMinutesListRequest
     * @return QueryCreateMinutesListResponse
     */
    public QueryCreateMinutesListResponse queryCreateMinutesList(QueryCreateMinutesListRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryCreateMinutesListHeaders headers = new QueryCreateMinutesListHeaders();
        return this.queryCreateMinutesListWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询A1设备状态</p>
     * 
     * @param request QueryDingTalkAoneDeviceStatusRequest
     * @param headers QueryDingTalkAoneDeviceStatusHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryDingTalkAoneDeviceStatusResponse
     */
    public QueryDingTalkAoneDeviceStatusResponse queryDingTalkAoneDeviceStatusWithOptions(QueryDingTalkAoneDeviceStatusRequest request, QueryDingTalkAoneDeviceStatusHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.sn)) {
            body.put("sn", request.sn);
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
            new TeaPair("action", "QueryDingTalkAoneDeviceStatus"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/smartdevice/device/status"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryDingTalkAoneDeviceStatusResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询A1设备状态</p>
     * 
     * @param request QueryDingTalkAoneDeviceStatusRequest
     * @return QueryDingTalkAoneDeviceStatusResponse
     */
    public QueryDingTalkAoneDeviceStatusResponse queryDingTalkAoneDeviceStatus(QueryDingTalkAoneDeviceStatusRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryDingTalkAoneDeviceStatusHeaders headers = new QueryDingTalkAoneDeviceStatusHeaders();
        return this.queryDingTalkAoneDeviceStatusWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询A2企业版设备位置</p>
     * 
     * @param request QueryDingTalkAtwoDeviceLocationRequest
     * @param headers QueryDingTalkAtwoDeviceLocationHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryDingTalkAtwoDeviceLocationResponse
     */
    public QueryDingTalkAtwoDeviceLocationResponse queryDingTalkAtwoDeviceLocationWithOptions(QueryDingTalkAtwoDeviceLocationRequest request, QueryDingTalkAtwoDeviceLocationHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.sn)) {
            body.put("sn", request.sn);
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
            new TeaPair("action", "QueryDingTalkAtwoDeviceLocation"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/smartdevice/device/location"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryDingTalkAtwoDeviceLocationResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询A2企业版设备位置</p>
     * 
     * @param request QueryDingTalkAtwoDeviceLocationRequest
     * @return QueryDingTalkAtwoDeviceLocationResponse
     */
    public QueryDingTalkAtwoDeviceLocationResponse queryDingTalkAtwoDeviceLocation(QueryDingTalkAtwoDeviceLocationRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryDingTalkAtwoDeviceLocationHeaders headers = new QueryDingTalkAtwoDeviceLocationHeaders();
        return this.queryDingTalkAtwoDeviceLocationWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询闪记基本信息</p>
     * 
     * @param request QueryMinutesBasicInfoRequest
     * @param headers QueryMinutesBasicInfoHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryMinutesBasicInfoResponse
     */
    public QueryMinutesBasicInfoResponse queryMinutesBasicInfoWithOptions(QueryMinutesBasicInfoRequest request, QueryMinutesBasicInfoHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.taskUuid)) {
            query.put("taskUuid", request.taskUuid);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "QueryMinutesBasicInfo"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/queryMinutesBasicInfo"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryMinutesBasicInfoResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询闪记基本信息</p>
     * 
     * @param request QueryMinutesBasicInfoRequest
     * @return QueryMinutesBasicInfoResponse
     */
    public QueryMinutesBasicInfoResponse queryMinutesBasicInfo(QueryMinutesBasicInfoRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryMinutesBasicInfoHeaders headers = new QueryMinutesBasicInfoHeaders();
        return this.queryMinutesBasicInfoWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询听记智能章节列表</p>
     * 
     * @param request QueryMinutesChaptersRequest
     * @param headers QueryMinutesChaptersHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryMinutesChaptersResponse
     */
    public QueryMinutesChaptersResponse queryMinutesChaptersWithOptions(String taskUuid, QueryMinutesChaptersRequest request, QueryMinutesChaptersHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "QueryMinutesChapters"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/" + taskUuid + "/chapters"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryMinutesChaptersResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询听记智能章节列表</p>
     * 
     * @param request QueryMinutesChaptersRequest
     * @return QueryMinutesChaptersResponse
     */
    public QueryMinutesChaptersResponse queryMinutesChapters(String taskUuid, QueryMinutesChaptersRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryMinutesChaptersHeaders headers = new QueryMinutesChaptersHeaders();
        return this.queryMinutesChaptersWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询闪记关键字</p>
     * 
     * @param request QueryMinutesKeywordRequest
     * @param headers QueryMinutesKeywordHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryMinutesKeywordResponse
     */
    public QueryMinutesKeywordResponse queryMinutesKeywordWithOptions(String taskUuid, QueryMinutesKeywordRequest request, QueryMinutesKeywordHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "QueryMinutesKeyword"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/" + taskUuid + "/keywords"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryMinutesKeywordResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询闪记关键字</p>
     * 
     * @param request QueryMinutesKeywordRequest
     * @return QueryMinutesKeywordResponse
     */
    public QueryMinutesKeywordResponse queryMinutesKeyword(String taskUuid, QueryMinutesKeywordRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryMinutesKeywordHeaders headers = new QueryMinutesKeywordHeaders();
        return this.queryMinutesKeywordWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询单篇听记的位置信息</p>
     * 
     * @param request QueryMinutesLocationRequest
     * @param headers QueryMinutesLocationHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryMinutesLocationResponse
     */
    public QueryMinutesLocationResponse queryMinutesLocationWithOptions(String taskUuid, QueryMinutesLocationRequest request, QueryMinutesLocationHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "QueryMinutesLocation"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/" + taskUuid + "/location"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryMinutesLocationResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询单篇听记的位置信息</p>
     * 
     * @param request QueryMinutesLocationRequest
     * @return QueryMinutesLocationResponse
     */
    public QueryMinutesLocationResponse queryMinutesLocation(String taskUuid, QueryMinutesLocationRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryMinutesLocationHeaders headers = new QueryMinutesLocationHeaders();
        return this.queryMinutesLocationWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询闪记媒体播放信息</p>
     * 
     * @param request QueryMinutesPlayInfoRequest
     * @param headers QueryMinutesPlayInfoHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryMinutesPlayInfoResponse
     */
    public QueryMinutesPlayInfoResponse queryMinutesPlayInfoWithOptions(String taskUuid, QueryMinutesPlayInfoRequest request, QueryMinutesPlayInfoHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "QueryMinutesPlayInfo"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/tasks/" + taskUuid + "/playInfos"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryMinutesPlayInfoResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询闪记媒体播放信息</p>
     * 
     * @param request QueryMinutesPlayInfoRequest
     * @return QueryMinutesPlayInfoResponse
     */
    public QueryMinutesPlayInfoResponse queryMinutesPlayInfo(String taskUuid, QueryMinutesPlayInfoRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryMinutesPlayInfoHeaders headers = new QueryMinutesPlayInfoHeaders();
        return this.queryMinutesPlayInfoWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取与我共享闪记列表</p>
     * 
     * @param request QueryMinutesShareListRequest
     * @param headers QueryMinutesShareListHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryMinutesShareListResponse
     */
    public QueryMinutesShareListResponse queryMinutesShareListWithOptions(QueryMinutesShareListRequest request, QueryMinutesShareListHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.gmtCreateEnd)) {
            query.put("gmtCreateEnd", request.gmtCreateEnd);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.gmtCreateStart)) {
            query.put("gmtCreateStart", request.gmtCreateStart);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.scene)) {
            query.put("scene", request.scene);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "QueryMinutesShareList"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/shareLists"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryMinutesShareListResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取与我共享闪记列表</p>
     * 
     * @param request QueryMinutesShareListRequest
     * @return QueryMinutesShareListResponse
     */
    public QueryMinutesShareListResponse queryMinutesShareList(QueryMinutesShareListRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryMinutesShareListHeaders headers = new QueryMinutesShareListHeaders();
        return this.queryMinutesShareListWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询闪记状态</p>
     * 
     * @param request QueryMinutesStatusRequest
     * @param headers QueryMinutesStatusHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryMinutesStatusResponse
     */
    public QueryMinutesStatusResponse queryMinutesStatusWithOptions(String taskUuid, QueryMinutesStatusRequest request, QueryMinutesStatusHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "QueryMinutesStatus"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/" + taskUuid + "/taskStatus"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryMinutesStatusResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询闪记状态</p>
     * 
     * @param request QueryMinutesStatusRequest
     * @return QueryMinutesStatusResponse
     */
    public QueryMinutesStatusResponse queryMinutesStatus(String taskUuid, QueryMinutesStatusRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryMinutesStatusHeaders headers = new QueryMinutesStatusHeaders();
        return this.queryMinutesStatusWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询闪记转写文本内容</p>
     * 
     * @param request QueryMinutesTextRequest
     * @param headers QueryMinutesTextHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryMinutesTextResponse
     */
    public QueryMinutesTextResponse queryMinutesTextWithOptions(String taskUuid, QueryMinutesTextRequest request, QueryMinutesTextHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.direction)) {
            query.put("direction", request.direction);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "QueryMinutesText"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/" + taskUuid + "/textInfos"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryMinutesTextResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询闪记转写文本内容</p>
     * 
     * @param request QueryMinutesTextRequest
     * @return QueryMinutesTextResponse
     */
    public QueryMinutesTextResponse queryMinutesText(String taskUuid, QueryMinutesTextRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryMinutesTextHeaders headers = new QueryMinutesTextHeaders();
        return this.queryMinutesTextWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询闪记待办</p>
     * 
     * @param request QueryMinutesTodoRequest
     * @param headers QueryMinutesTodoHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryMinutesTodoResponse
     */
    public QueryMinutesTodoResponse queryMinutesTodoWithOptions(String taskUuid, QueryMinutesTodoRequest request, QueryMinutesTodoHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "QueryMinutesTodo"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/" + taskUuid + "/todos"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryMinutesTodoResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询闪记待办</p>
     * 
     * @param request QueryMinutesTodoRequest
     * @return QueryMinutesTodoResponse
     */
    public QueryMinutesTodoResponse queryMinutesTodo(String taskUuid, QueryMinutesTodoRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryMinutesTodoHeaders headers = new QueryMinutesTodoHeaders();
        return this.queryMinutesTodoWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询企业所有自定义纪要模板列表</p>
     * 
     * @param request QueryOrgDiyTemplatesRequest
     * @param headers QueryOrgDiyTemplatesHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryOrgDiyTemplatesResponse
     */
    public QueryOrgDiyTemplatesResponse queryOrgDiyTemplatesWithOptions(QueryOrgDiyTemplatesRequest request, QueryOrgDiyTemplatesHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "QueryOrgDiyTemplates"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/diyTemplates/orgDeclared"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryOrgDiyTemplatesResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询企业所有自定义纪要模板列表</p>
     * 
     * @param request QueryOrgDiyTemplatesRequest
     * @return QueryOrgDiyTemplatesResponse
     */
    public QueryOrgDiyTemplatesResponse queryOrgDiyTemplates(QueryOrgDiyTemplatesRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryOrgDiyTemplatesHeaders headers = new QueryOrgDiyTemplatesHeaders();
        return this.queryOrgDiyTemplatesWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询预约会议闪记列表</p>
     * 
     * @param request QueryScheduleConfMinutesRequest
     * @param headers QueryScheduleConfMinutesHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryScheduleConfMinutesResponse
     */
    public QueryScheduleConfMinutesResponse queryScheduleConfMinutesWithOptions(String scheduleConferenceId, QueryScheduleConfMinutesRequest request, QueryScheduleConfMinutesHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.eventId)) {
            query.put("eventId", request.eventId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "QueryScheduleConfMinutes"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/scheduleConference/" + scheduleConferenceId + "/minutes"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryScheduleConfMinutesResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询预约会议闪记列表</p>
     * 
     * @param request QueryScheduleConfMinutesRequest
     * @return QueryScheduleConfMinutesResponse
     */
    public QueryScheduleConfMinutesResponse queryScheduleConfMinutes(String scheduleConferenceId, QueryScheduleConfMinutesRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryScheduleConfMinutesHeaders headers = new QueryScheduleConfMinutesHeaders();
        return this.queryScheduleConfMinutesWithOptions(scheduleConferenceId, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询A1分析小助理</p>
     * 
     * @param request QuerySmartDeviceAiSceneByIdRequest
     * @param headers QuerySmartDeviceAiSceneByIdHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QuerySmartDeviceAiSceneByIdResponse
     */
    public QuerySmartDeviceAiSceneByIdResponse querySmartDeviceAiSceneByIdWithOptions(QuerySmartDeviceAiSceneByIdRequest request, QuerySmartDeviceAiSceneByIdHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.agentInstanceId)) {
            body.put("agentInstanceId", request.agentInstanceId);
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
            new TeaPair("action", "QuerySmartDeviceAiSceneById"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/smartdevice/aiscene"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QuerySmartDeviceAiSceneByIdResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询A1分析小助理</p>
     * 
     * @param request QuerySmartDeviceAiSceneByIdRequest
     * @return QuerySmartDeviceAiSceneByIdResponse
     */
    public QuerySmartDeviceAiSceneByIdResponse querySmartDeviceAiSceneById(QuerySmartDeviceAiSceneByIdRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QuerySmartDeviceAiSceneByIdHeaders headers = new QuerySmartDeviceAiSceneByIdHeaders();
        return this.querySmartDeviceAiSceneByIdWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询A1分析小助理能力模板</p>
     * 
     * @param request QuerySmartDeviceAiScenePromptTemplateByIdsRequest
     * @param headers QuerySmartDeviceAiScenePromptTemplateByIdsHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QuerySmartDeviceAiScenePromptTemplateByIdsResponse
     */
    public QuerySmartDeviceAiScenePromptTemplateByIdsResponse querySmartDeviceAiScenePromptTemplateByIdsWithOptions(QuerySmartDeviceAiScenePromptTemplateByIdsRequest request, QuerySmartDeviceAiScenePromptTemplateByIdsHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.agentInstanceId)) {
            body.put("agentInstanceId", request.agentInstanceId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.agentPromptTemplateIds)) {
            body.put("agentPromptTemplateIds", request.agentPromptTemplateIds);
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
            new TeaPair("action", "QuerySmartDeviceAiScenePromptTemplateByIds"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/smartdevice/aiscene/promptTemplate"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QuerySmartDeviceAiScenePromptTemplateByIdsResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询A1分析小助理能力模板</p>
     * 
     * @param request QuerySmartDeviceAiScenePromptTemplateByIdsRequest
     * @return QuerySmartDeviceAiScenePromptTemplateByIdsResponse
     */
    public QuerySmartDeviceAiScenePromptTemplateByIdsResponse querySmartDeviceAiScenePromptTemplateByIds(QuerySmartDeviceAiScenePromptTemplateByIdsRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QuerySmartDeviceAiScenePromptTemplateByIdsHeaders headers = new QuerySmartDeviceAiScenePromptTemplateByIdsHeaders();
        return this.querySmartDeviceAiScenePromptTemplateByIdsWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询DingTalkA1小助理分析</p>
     * 
     * @param request QuerySmartDeviceAiSummaryRequest
     * @param headers QuerySmartDeviceAiSummaryHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QuerySmartDeviceAiSummaryResponse
     */
    public QuerySmartDeviceAiSummaryResponse querySmartDeviceAiSummaryWithOptions(QuerySmartDeviceAiSummaryRequest request, QuerySmartDeviceAiSummaryHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.agentId)) {
            body.put("agentId", request.agentId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.openFileId)) {
            body.put("openFileId", request.openFileId);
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
            new TeaPair("action", "QuerySmartDeviceAiSummary"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/smartdevice/aisummary"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QuerySmartDeviceAiSummaryResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询DingTalkA1小助理分析</p>
     * 
     * @param request QuerySmartDeviceAiSummaryRequest
     * @return QuerySmartDeviceAiSummaryResponse
     */
    public QuerySmartDeviceAiSummaryResponse querySmartDeviceAiSummary(QuerySmartDeviceAiSummaryRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QuerySmartDeviceAiSummaryHeaders headers = new QuerySmartDeviceAiSummaryHeaders();
        return this.querySmartDeviceAiSummaryWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>根据模板id查询摘要</p>
     * 
     * @param request QuerySummaryWithTemplateRequest
     * @param headers QuerySummaryWithTemplateHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QuerySummaryWithTemplateResponse
     */
    public QuerySummaryWithTemplateResponse querySummaryWithTemplateWithOptions(String taskUuid, QuerySummaryWithTemplateRequest request, QuerySummaryWithTemplateHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.diyTemplateVersion)) {
            query.put("diyTemplateVersion", request.diyTemplateVersion);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.summaryTemplateId)) {
            query.put("summaryTemplateId", request.summaryTemplateId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.summaryTemplateType)) {
            query.put("summaryTemplateType", request.summaryTemplateType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "QuerySummaryWithTemplate"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/tasks/" + taskUuid + "/summary/template"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QuerySummaryWithTemplateResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>根据模板id查询摘要</p>
     * 
     * @param request QuerySummaryWithTemplateRequest
     * @return QuerySummaryWithTemplateResponse
     */
    public QuerySummaryWithTemplateResponse querySummaryWithTemplate(String taskUuid, QuerySummaryWithTemplateRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QuerySummaryWithTemplateHeaders headers = new QuerySummaryWithTemplateHeaders();
        return this.querySummaryWithTemplateWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询上传视频播放信息</p>
     * 
     * @param request QueryUploadVideoPlayInfoRequest
     * @param headers QueryUploadVideoPlayInfoHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryUploadVideoPlayInfoResponse
     */
    public QueryUploadVideoPlayInfoResponse queryUploadVideoPlayInfoWithOptions(String videoId, QueryUploadVideoPlayInfoRequest request, QueryUploadVideoPlayInfoHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "QueryUploadVideoPlayInfo"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/uploadVideos/" + videoId + "/playInfos"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryUploadVideoPlayInfoResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询上传视频播放信息</p>
     * 
     * @param request QueryUploadVideoPlayInfoRequest
     * @return QueryUploadVideoPlayInfoResponse
     */
    public QueryUploadVideoPlayInfoResponse queryUploadVideoPlayInfo(String videoId, QueryUploadVideoPlayInfoRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryUploadVideoPlayInfoHeaders headers = new QueryUploadVideoPlayInfoHeaders();
        return this.queryUploadVideoPlayInfoWithOptions(videoId, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询用户可见的企业自定义纪要模版列表</p>
     * 
     * @param request QueryUserAvailableDiyTemplatesRequest
     * @param headers QueryUserAvailableDiyTemplatesHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryUserAvailableDiyTemplatesResponse
     */
    public QueryUserAvailableDiyTemplatesResponse queryUserAvailableDiyTemplatesWithOptions(QueryUserAvailableDiyTemplatesRequest request, QueryUserAvailableDiyTemplatesHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "QueryUserAvailableDiyTemplates"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/diyTemplates/userAvailable"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryUserAvailableDiyTemplatesResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询用户可见的企业自定义纪要模版列表</p>
     * 
     * @param request QueryUserAvailableDiyTemplatesRequest
     * @return QueryUserAvailableDiyTemplatesResponse
     */
    public QueryUserAvailableDiyTemplatesResponse queryUserAvailableDiyTemplates(QueryUserAvailableDiyTemplatesRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryUserAvailableDiyTemplatesHeaders headers = new QueryUserAvailableDiyTemplatesHeaders();
        return this.queryUserAvailableDiyTemplatesWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询指定用户对某篇听记的权限</p>
     * 
     * @param request QueryUserMinutesPermissionRequest
     * @param headers QueryUserMinutesPermissionHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryUserMinutesPermissionResponse
     */
    public QueryUserMinutesPermissionResponse queryUserMinutesPermissionWithOptions(String taskUuid, String unionId, QueryUserMinutesPermissionRequest request, QueryUserMinutesPermissionHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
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
            new TeaPair("action", "QueryUserMinutesPermission"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/tasks/" + taskUuid + "/permissions/" + unionId + ""),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryUserMinutesPermissionResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询指定用户对某篇听记的权限</p>
     * 
     * @param request QueryUserMinutesPermissionRequest
     * @return QueryUserMinutesPermissionResponse
     */
    public QueryUserMinutesPermissionResponse queryUserMinutesPermission(String taskUuid, String unionId, QueryUserMinutesPermissionRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryUserMinutesPermissionHeaders headers = new QueryUserMinutesPermissionHeaders();
        return this.queryUserMinutesPermissionWithOptions(taskUuid, unionId, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>重新生成听记智能章节</p>
     * 
     * @param request RegenerateChaptersRequest
     * @param headers RegenerateChaptersHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return RegenerateChaptersResponse
     */
    public RegenerateChaptersResponse regenerateChaptersWithOptions(RegenerateChaptersRequest request, RegenerateChaptersHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.taskUuid)) {
            query.put("taskUuid", request.taskUuid);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.customPrompt)) {
            body.put("customPrompt", request.customPrompt);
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
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query)),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "RegenerateChapters"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/chapters/regenerate"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new RegenerateChaptersResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>重新生成听记智能章节</p>
     * 
     * @param request RegenerateChaptersRequest
     * @return RegenerateChaptersResponse
     */
    public RegenerateChaptersResponse regenerateChapters(RegenerateChaptersRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        RegenerateChaptersHeaders headers = new RegenerateChaptersHeaders();
        return this.regenerateChaptersWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>发送智能硬件录音指令</p>
     * 
     * @param request SendSmartDeviceRecordCommandRequest
     * @param headers SendSmartDeviceRecordCommandHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SendSmartDeviceRecordCommandResponse
     */
    public SendSmartDeviceRecordCommandResponse sendSmartDeviceRecordCommandWithOptions(SendSmartDeviceRecordCommandRequest request, SendSmartDeviceRecordCommandHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.action)) {
            body.put("action", request.action);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.attributes)) {
            body.put("attributes", request.attributes);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.expireTime)) {
            body.put("expireTime", request.expireTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sn)) {
            body.put("sn", request.sn);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.taskType)) {
            body.put("taskType", request.taskType);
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
            new TeaPair("action", "SendSmartDeviceRecordCommand"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/smartdevice/record/command"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SendSmartDeviceRecordCommandResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>发送智能硬件录音指令</p>
     * 
     * @param request SendSmartDeviceRecordCommandRequest
     * @return SendSmartDeviceRecordCommandResponse
     */
    public SendSmartDeviceRecordCommandResponse sendSmartDeviceRecordCommand(SendSmartDeviceRecordCommandRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SendSmartDeviceRecordCommandHeaders headers = new SendSmartDeviceRecordCommandHeaders();
        return this.sendSmartDeviceRecordCommandWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>自定义A1相关听记详情页tab</p>
     * 
     * @param request SetA1DetailPageCustomTabRequest
     * @param headers SetA1DetailPageCustomTabHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SetA1DetailPageCustomTabResponse
     */
    public SetA1DetailPageCustomTabResponse setA1DetailPageCustomTabWithOptions(String taskUuid, SetA1DetailPageCustomTabRequest request, SetA1DetailPageCustomTabHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.preserveA1AnalyzeTab)) {
            query.put("preserveA1AnalyzeTab", request.preserveA1AnalyzeTab);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.customTabList)) {
            body.put("customTabList", request.customTabList);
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
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query)),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "SetA1DetailPageCustomTab"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/tasks/" + taskUuid + "/a1CustomTabs"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SetA1DetailPageCustomTabResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>自定义A1相关听记详情页tab</p>
     * 
     * @param request SetA1DetailPageCustomTabRequest
     * @return SetA1DetailPageCustomTabResponse
     */
    public SetA1DetailPageCustomTabResponse setA1DetailPageCustomTab(String taskUuid, SetA1DetailPageCustomTabRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SetA1DetailPageCustomTabHeaders headers = new SetA1DetailPageCustomTabHeaders();
        return this.setA1DetailPageCustomTabWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>自定义听记详情页tab</p>
     * 
     * @param request SetDetailPageCustomTabRequest
     * @param headers SetDetailPageCustomTabHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SetDetailPageCustomTabResponse
     */
    public SetDetailPageCustomTabResponse setDetailPageCustomTabWithOptions(String taskUuid, SetDetailPageCustomTabRequest request, SetDetailPageCustomTabHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.customTabList)) {
            body.put("customTabList", request.customTabList);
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
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query)),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "SetDetailPageCustomTab"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/tasks/" + taskUuid + "/customTabs"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SetDetailPageCustomTabResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>自定义听记详情页tab</p>
     * 
     * @param request SetDetailPageCustomTabRequest
     * @return SetDetailPageCustomTabResponse
     */
    public SetDetailPageCustomTabResponse setDetailPageCustomTab(String taskUuid, SetDetailPageCustomTabRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SetDetailPageCustomTabHeaders headers = new SetDetailPageCustomTabHeaders();
        return this.setDetailPageCustomTabWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>配置应用在听记录制页的自定义Tab</p>
     * 
     * @param request SetInProgressCustomTabsRequest
     * @param headers SetInProgressCustomTabsHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SetInProgressCustomTabsResponse
     */
    public SetInProgressCustomTabsResponse setInProgressCustomTabsWithOptions(SetInProgressCustomTabsRequest request, SetInProgressCustomTabsHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.customTabList)) {
            body.put("customTabList", request.customTabList);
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
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query)),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "SetInProgressCustomTabs"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/apps/settings/inProgressTabs"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SetInProgressCustomTabsResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>配置应用在听记录制页的自定义Tab</p>
     * 
     * @param request SetInProgressCustomTabsRequest
     * @return SetInProgressCustomTabsResponse
     */
    public SetInProgressCustomTabsResponse setInProgressCustomTabs(SetInProgressCustomTabsRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SetInProgressCustomTabsHeaders headers = new SetInProgressCustomTabsHeaders();
        return this.setInProgressCustomTabsWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>设置AI纪要待办模块可见性</p>
     * 
     * @param request SetMinutesTodosVisibleRequest
     * @param headers SetMinutesTodosVisibleHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SetMinutesTodosVisibleResponse
     */
    public SetMinutesTodosVisibleResponse setMinutesTodosVisibleWithOptions(String taskUuid, SetMinutesTodosVisibleRequest request, SetMinutesTodosVisibleHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.todosVisible)) {
            body.put("todosVisible", request.todosVisible);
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
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query)),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "SetMinutesTodosVisible"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/tasks/" + taskUuid + "/todosVisible"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SetMinutesTodosVisibleResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>设置AI纪要待办模块可见性</p>
     * 
     * @param request SetMinutesTodosVisibleRequest
     * @return SetMinutesTodosVisibleResponse
     */
    public SetMinutesTodosVisibleResponse setMinutesTodosVisible(String taskUuid, SetMinutesTodosVisibleRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SetMinutesTodosVisibleHeaders headers = new SetMinutesTodosVisibleHeaders();
        return this.setMinutesTodosVisibleWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>更新闪记标题</p>
     * 
     * @param request UpdateMinutesTitleRequest
     * @param headers UpdateMinutesTitleHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdateMinutesTitleResponse
     */
    public UpdateMinutesTitleResponse updateMinutesTitleWithOptions(String taskUuid, UpdateMinutesTitleRequest request, UpdateMinutesTitleHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.title)) {
            query.put("title", request.title);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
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
            new TeaPair("action", "UpdateMinutesTitle"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/flashMinutes/tasks/" + taskUuid + "/titles"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdateMinutesTitleResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>更新闪记标题</p>
     * 
     * @param request UpdateMinutesTitleRequest
     * @return UpdateMinutesTitleResponse
     */
    public UpdateMinutesTitleResponse updateMinutesTitle(String taskUuid, UpdateMinutesTitleRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdateMinutesTitleHeaders headers = new UpdateMinutesTitleHeaders();
        return this.updateMinutesTitleWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>更新下次设备录音属性</p>
     * 
     * @param request UpdateNextDeviceRecordTaskAttributesRequest
     * @param headers UpdateNextDeviceRecordTaskAttributesHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdateNextDeviceRecordTaskAttributesResponse
     */
    public UpdateNextDeviceRecordTaskAttributesResponse updateNextDeviceRecordTaskAttributesWithOptions(UpdateNextDeviceRecordTaskAttributesRequest request, UpdateNextDeviceRecordTaskAttributesHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.attributes)) {
            body.put("attributes", request.attributes);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sn)) {
            body.put("sn", request.sn);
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
            new TeaPair("action", "UpdateNextDeviceRecordTaskAttributes"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/smartdevice/task/record/attributes"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdateNextDeviceRecordTaskAttributesResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>更新下次设备录音属性</p>
     * 
     * @param request UpdateNextDeviceRecordTaskAttributesRequest
     * @return UpdateNextDeviceRecordTaskAttributesResponse
     */
    public UpdateNextDeviceRecordTaskAttributesResponse updateNextDeviceRecordTaskAttributes(UpdateNextDeviceRecordTaskAttributesRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdateNextDeviceRecordTaskAttributesHeaders headers = new UpdateNextDeviceRecordTaskAttributesHeaders();
        return this.updateNextDeviceRecordTaskAttributesWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>更新听记权限</p>
     * 
     * @param request UpdatePermissionRequest
     * @param headers UpdatePermissionHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdatePermissionResponse
     */
    public UpdatePermissionResponse updatePermissionWithOptions(String taskUuid, UpdatePermissionRequest request, UpdatePermissionHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionId)) {
            query.put("unionId", request.unionId);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.memberInfoList)) {
            body.put("memberInfoList", request.memberInfoList);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.memberPermissionOperations)) {
            body.put("memberPermissionOperations", request.memberPermissionOperations);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.opType)) {
            body.put("opType", request.opType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.resetMode)) {
            body.put("resetMode", request.resetMode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.roleCode)) {
            body.put("roleCode", request.roleCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.roleSubResourceIds)) {
            body.put("roleSubResourceIds", request.roleSubResourceIds);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.shareScope)) {
            body.put("shareScope", request.shareScope);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.shareScopeConfig)) {
            body.put("shareScopeConfig", request.shareScopeConfig);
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
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query)),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "UpdatePermission"),
            new TeaPair("version", "minutes_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/minutes/" + taskUuid + "/permission"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdatePermissionResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>更新听记权限</p>
     * 
     * @param request UpdatePermissionRequest
     * @return UpdatePermissionResponse
     */
    public UpdatePermissionResponse updatePermission(String taskUuid, UpdatePermissionRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdatePermissionHeaders headers = new UpdatePermissionHeaders();
        return this.updatePermissionWithOptions(taskUuid, request, headers, runtime);
    }
}
