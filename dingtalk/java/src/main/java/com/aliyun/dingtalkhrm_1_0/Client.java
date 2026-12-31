// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkhrm_1_0;

import com.aliyun.tea.*;
import com.aliyun.dingtalkhrm_1_0.models.*;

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
     * <p>附件授权</p>
     * 
     * @param request AISaleAttachmentPermissonRequest
     * @param headers AISaleAttachmentPermissonHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return AISaleAttachmentPermissonResponse
     */
    public AISaleAttachmentPermissonResponse aISaleAttachmentPermissonWithOptions(AISaleAttachmentPermissonRequest request, AISaleAttachmentPermissonHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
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
            new TeaPair("action", "AISaleAttachmentPermisson"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/ai-sale/api/v1/attachment/permission"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new AISaleAttachmentPermissonResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>附件授权</p>
     * 
     * @param request AISaleAttachmentPermissonRequest
     * @return AISaleAttachmentPermissonResponse
     */
    public AISaleAttachmentPermissonResponse aISaleAttachmentPermisson(AISaleAttachmentPermissonRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        AISaleAttachmentPermissonHeaders headers = new AISaleAttachmentPermissonHeaders();
        return this.aISaleAttachmentPermissonWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>AI营销创建实体</p>
     * 
     * @param request AISaleEntityCreateRequest
     * @param headers AISaleEntityCreateHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return AISaleEntityCreateResponse
     */
    public AISaleEntityCreateResponse aISaleEntityCreateWithOptions(AISaleEntityCreateRequest request, AISaleEntityCreateHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.entityId)) {
            body.put("entityId", request.entityId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.entityType)) {
            body.put("entityType", request.entityType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fieldInstances)) {
            body.put("fieldInstances", request.fieldInstances);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.source)) {
            body.put("source", request.source);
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
            new TeaPair("action", "AISaleEntityCreate"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/ai-sale/api/v1/entity/create"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new AISaleEntityCreateResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>AI营销创建实体</p>
     * 
     * @param request AISaleEntityCreateRequest
     * @return AISaleEntityCreateResponse
     */
    public AISaleEntityCreateResponse aISaleEntityCreate(AISaleEntityCreateRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        AISaleEntityCreateHeaders headers = new AISaleEntityCreateHeaders();
        return this.aISaleEntityCreateWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>AI营销实体详情查询</p>
     * 
     * @param request AISaleEntityDetailRequest
     * @param headers AISaleEntityDetailHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return AISaleEntityDetailResponse
     */
    public AISaleEntityDetailResponse aISaleEntityDetailWithOptions(AISaleEntityDetailRequest request, AISaleEntityDetailHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.entityId)) {
            body.put("entityId", request.entityId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.entityType)) {
            body.put("entityType", request.entityType);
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
            new TeaPair("action", "AISaleEntityDetail"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/ai-sale/api/v1/entity/detail"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new AISaleEntityDetailResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>AI营销实体详情查询</p>
     * 
     * @param request AISaleEntityDetailRequest
     * @return AISaleEntityDetailResponse
     */
    public AISaleEntityDetailResponse aISaleEntityDetail(AISaleEntityDetailRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        AISaleEntityDetailHeaders headers = new AISaleEntityDetailHeaders();
        return this.aISaleEntityDetailWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>AI营销实体列表查询</p>
     * 
     * @param request AISaleEntityListRequest
     * @param headers AISaleEntityListHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return AISaleEntityListResponse
     */
    public AISaleEntityListResponse aISaleEntityListWithOptions(AISaleEntityListRequest request, AISaleEntityListHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.conditions)) {
            body.put("conditions", request.conditions);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.cursor)) {
            body.put("cursor", request.cursor);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.entityType)) {
            body.put("entityType", request.entityType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.pageSize)) {
            body.put("pageSize", request.pageSize);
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
            new TeaPair("action", "AISaleEntityList"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/ai-sale/api/v1/entity/list"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new AISaleEntityListResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>AI营销实体列表查询</p>
     * 
     * @param request AISaleEntityListRequest
     * @return AISaleEntityListResponse
     */
    public AISaleEntityListResponse aISaleEntityList(AISaleEntityListRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        AISaleEntityListHeaders headers = new AISaleEntityListHeaders();
        return this.aISaleEntityListWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>AI营销实体更新</p>
     * 
     * @param request AISaleEntityUpdateRequest
     * @param headers AISaleEntityUpdateHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return AISaleEntityUpdateResponse
     */
    public AISaleEntityUpdateResponse aISaleEntityUpdateWithOptions(AISaleEntityUpdateRequest request, AISaleEntityUpdateHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.entityId)) {
            body.put("entityId", request.entityId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.entityType)) {
            body.put("entityType", request.entityType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fieldInstances)) {
            body.put("fieldInstances", request.fieldInstances);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.source)) {
            body.put("source", request.source);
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
            new TeaPair("action", "AISaleEntityUpdate"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/ai-sale/api/v1/entity/update"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new AISaleEntityUpdateResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>AI营销实体更新</p>
     * 
     * @param request AISaleEntityUpdateRequest
     * @return AISaleEntityUpdateResponse
     */
    public AISaleEntityUpdateResponse aISaleEntityUpdate(AISaleEntityUpdateRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        AISaleEntityUpdateHeaders headers = new AISaleEntityUpdateHeaders();
        return this.aISaleEntityUpdateWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>AI营销活动听记总结分析</p>
     * 
     * @param request AISaleFlashMinutesAnalysisRequest
     * @param headers AISaleFlashMinutesAnalysisHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return AISaleFlashMinutesAnalysisResponse
     */
    public AISaleFlashMinutesAnalysisResponse aISaleFlashMinutesAnalysisWithOptions(AISaleFlashMinutesAnalysisRequest request, AISaleFlashMinutesAnalysisHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.entityId)) {
            body.put("entityId", request.entityId);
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
            new TeaPair("action", "AISaleFlashMinutesAnalysis"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/ai-sale/api/v1/common/flashMinutesAnalysis"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new AISaleFlashMinutesAnalysisResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>AI营销活动听记总结分析</p>
     * 
     * @param request AISaleFlashMinutesAnalysisRequest
     * @return AISaleFlashMinutesAnalysisResponse
     */
    public AISaleFlashMinutesAnalysisResponse aISaleFlashMinutesAnalysis(AISaleFlashMinutesAnalysisRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        AISaleFlashMinutesAnalysisHeaders headers = new AISaleFlashMinutesAnalysisHeaders();
        return this.aISaleFlashMinutesAnalysisWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>活动助理记忆列表查询</p>
     * 
     * @param request AISaleGetMemoryRequest
     * @param headers AISaleGetMemoryHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return AISaleGetMemoryResponse
     */
    public AISaleGetMemoryResponse aISaleGetMemoryWithOptions(AISaleGetMemoryRequest request, AISaleGetMemoryHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.creatorId)) {
            body.put("creatorId", request.creatorId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.cursor)) {
            body.put("cursor", request.cursor);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.customerScopeId)) {
            body.put("customerScopeId", request.customerScopeId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.entityId)) {
            body.put("entityId", request.entityId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.entityIds)) {
            body.put("entityIds", request.entityIds);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.entityType)) {
            body.put("entityType", request.entityType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.keyword)) {
            body.put("keyword", request.keyword);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.memoryCategory)) {
            body.put("memoryCategory", request.memoryCategory);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.minImportance)) {
            body.put("minImportance", request.minImportance);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.pageSize)) {
            body.put("pageSize", request.pageSize);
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
            new TeaPair("action", "AISaleGetMemory"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/ai-sale/api/v1/memory/list"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new AISaleGetMemoryResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>活动助理记忆列表查询</p>
     * 
     * @param request AISaleGetMemoryRequest
     * @return AISaleGetMemoryResponse
     */
    public AISaleGetMemoryResponse aISaleGetMemory(AISaleGetMemoryRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        AISaleGetMemoryHeaders headers = new AISaleGetMemoryHeaders();
        return this.aISaleGetMemoryWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取AI营销实体定义信息</p>
     * 
     * @param request AISaleSchemaGetRequest
     * @param headers AISaleSchemaGetHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return AISaleSchemaGetResponse
     */
    public AISaleSchemaGetResponse aISaleSchemaGetWithOptions(AISaleSchemaGetRequest request, AISaleSchemaGetHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.entityType)) {
            body.put("entityType", request.entityType);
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
            new TeaPair("action", "AISaleSchemaGet"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/ai-sale/api/v1/schema/get"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new AISaleSchemaGetResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取AI营销实体定义信息</p>
     * 
     * @param request AISaleSchemaGetRequest
     * @return AISaleSchemaGetResponse
     */
    public AISaleSchemaGetResponse aISaleSchemaGet(AISaleSchemaGetRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        AISaleSchemaGetHeaders headers = new AISaleSchemaGetHeaders();
        return this.aISaleSchemaGetWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>AI营销的同步AI任务</p>
     * 
     * @param request AISaleSyncAiTaskRequest
     * @param headers AISaleSyncAiTaskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return AISaleSyncAiTaskResponse
     */
    public AISaleSyncAiTaskResponse aISaleSyncAiTaskWithOptions(AISaleSyncAiTaskRequest request, AISaleSyncAiTaskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.scenarioCode)) {
            body.put("scenarioCode", request.scenarioCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.userId)) {
            body.put("userId", request.userId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.userPrompt)) {
            body.put("userPrompt", request.userPrompt);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.variables)) {
            body.put("variables", request.variables);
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
            new TeaPair("action", "AISaleSyncAiTask"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/ai-sale/api/v1/common/executeSyncAiTask"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new AISaleSyncAiTaskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>AI营销的同步AI任务</p>
     * 
     * @param request AISaleSyncAiTaskRequest
     * @return AISaleSyncAiTaskResponse
     */
    public AISaleSyncAiTaskResponse aISaleSyncAiTask(AISaleSyncAiTaskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        AISaleSyncAiTaskHeaders headers = new AISaleSyncAiTaskHeaders();
        return this.aISaleSyncAiTaskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>AI营销任务结果查询</p>
     * 
     * @param request AISaleTaskResultRequest
     * @param headers AISaleTaskResultHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return AISaleTaskResultResponse
     */
    public AISaleTaskResultResponse aISaleTaskResultWithOptions(AISaleTaskResultRequest request, AISaleTaskResultHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.taskId)) {
            body.put("taskId", request.taskId);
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
            new TeaPair("action", "AISaleTaskResult"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/ai-sale/api/v1/common/taskResult"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new AISaleTaskResultResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>AI营销任务结果查询</p>
     * 
     * @param request AISaleTaskResultRequest
     * @return AISaleTaskResultResponse
     */
    public AISaleTaskResultResponse aISaleTaskResult(AISaleTaskResultRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        AISaleTaskResultHeaders headers = new AISaleTaskResultHeaders();
        return this.aISaleTaskResultWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>添加自定义花名册字段</p>
     * 
     * @param request AddCustomRosterFieldRequest
     * @param headers AddCustomRosterFieldHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return AddCustomRosterFieldResponse
     */
    public AddCustomRosterFieldResponse addCustomRosterFieldWithOptions(AddCustomRosterFieldRequest request, AddCustomRosterFieldHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.editFromEmployeeFlag)) {
            body.put("editFromEmployeeFlag", request.editFromEmployeeFlag);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fieldName)) {
            body.put("fieldName", request.fieldName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fieldType)) {
            body.put("fieldType", request.fieldType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.groupId)) {
            body.put("groupId", request.groupId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.hiddenFromEmployeeFlag)) {
            body.put("hiddenFromEmployeeFlag", request.hiddenFromEmployeeFlag);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.hint)) {
            body.put("hint", request.hint);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.noWatermark)) {
            body.put("noWatermark", request.noWatermark);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.numberDecimalPlace)) {
            body.put("numberDecimalPlace", request.numberDecimalPlace);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.numberFormatType)) {
            body.put("numberFormatType", request.numberFormatType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.numberValueType)) {
            body.put("numberValueType", request.numberValueType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.optionText)) {
            body.put("optionText", request.optionText);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.required)) {
            body.put("required", request.required);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.visibleByEmp)) {
            body.put("visibleByEmp", request.visibleByEmp);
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
            new TeaPair("action", "AddCustomRosterField"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/customRosterField/add"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new AddCustomRosterFieldResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>添加自定义花名册字段</p>
     * 
     * @param request AddCustomRosterFieldRequest
     * @return AddCustomRosterFieldResponse
     */
    public AddCustomRosterFieldResponse addCustomRosterField(AddCustomRosterFieldRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        AddCustomRosterFieldHeaders headers = new AddCustomRosterFieldHeaders();
        return this.addCustomRosterFieldWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>新增法人公司</p>
     * 
     * @param request AddHrmLegalEntityRequest
     * @param headers AddHrmLegalEntityHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return AddHrmLegalEntityResponse
     */
    public AddHrmLegalEntityResponse addHrmLegalEntityWithOptions(AddHrmLegalEntityRequest request, AddHrmLegalEntityHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.dingTenantId)) {
            query.put("dingTenantId", request.dingTenantId);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.createUserId)) {
            body.put("createUserId", request.createUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.ext)) {
            body.put("ext", request.ext);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.legalEntityName)) {
            body.put("legalEntityName", request.legalEntityName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.legalEntityShortName)) {
            body.put("legalEntityShortName", request.legalEntityShortName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.legalEntityStatus)) {
            body.put("legalEntityStatus", request.legalEntityStatus);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.legalPersonName)) {
            body.put("legalPersonName", request.legalPersonName);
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
            new TeaPair("action", "AddHrmLegalEntity"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/masters/legalEntities/companies"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new AddHrmLegalEntityResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>新增法人公司</p>
     * 
     * @param request AddHrmLegalEntityRequest
     * @return AddHrmLegalEntityResponse
     */
    public AddHrmLegalEntityResponse addHrmLegalEntity(AddHrmLegalEntityRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        AddHrmLegalEntityHeaders headers = new AddHrmLegalEntityHeaders();
        return this.addHrmLegalEntityWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事添加待入职员工信息(支持花名册数据和分组明细更新)</p>
     * 
     * @param request AddHrmPreentryRequest
     * @param headers AddHrmPreentryHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return AddHrmPreentryResponse
     */
    public AddHrmPreentryResponse addHrmPreentryWithOptions(AddHrmPreentryRequest request, AddHrmPreentryHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.agentId)) {
            body.put("agentId", request.agentId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.groups)) {
            body.put("groups", request.groups);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.mobile)) {
            body.put("mobile", request.mobile);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.name)) {
            body.put("name", request.name);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.needSendPreEntryMsg)) {
            body.put("needSendPreEntryMsg", request.needSendPreEntryMsg);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.preEntryTime)) {
            body.put("preEntryTime", request.preEntryTime);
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
            new TeaPair("action", "AddHrmPreentry"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/preentries"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new AddHrmPreentryResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事添加待入职员工信息(支持花名册数据和分组明细更新)</p>
     * 
     * @param request AddHrmPreentryRequest
     * @return AddHrmPreentryResponse
     */
    public AddHrmPreentryResponse addHrmPreentry(AddHrmPreentryRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        AddHrmPreentryHeaders headers = new AddHrmPreentryHeaders();
        return this.addHrmPreentryWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>新建花名册字段分组</p>
     * 
     * @param request AddRosterFieldFormRequest
     * @param headers AddRosterFieldFormHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return AddRosterFieldFormResponse
     */
    public AddRosterFieldFormResponse addRosterFieldFormWithOptions(AddRosterFieldFormRequest request, AddRosterFieldFormHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.detail)) {
            body.put("detail", request.detail);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.name)) {
            body.put("name", request.name);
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
            new TeaPair("action", "AddRosterFieldForm"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/rosterFieldForm/add"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new AddRosterFieldFormResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>新建花名册字段分组</p>
     * 
     * @param request AddRosterFieldFormRequest
     * @return AddRosterFieldFormResponse
     */
    public AddRosterFieldFormResponse addRosterFieldForm(AddRosterFieldFormRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        AddRosterFieldFormHeaders headers = new AddRosterFieldFormHeaders();
        return this.addRosterFieldFormWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>用于提供给独立部署的一方应用转换unionId（白名单策略）</p>
     * 
     * @param request ConvertUnionIdRequest
     * @param headers ConvertUnionIdHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ConvertUnionIdResponse
     */
    public ConvertUnionIdResponse convertUnionIdWithOptions(ConvertUnionIdRequest request, ConvertUnionIdHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.unionIdList)) {
            body.put("unionIdList", request.unionIdList);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.userIdList)) {
            body.put("userIdList", request.userIdList);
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
            new TeaPair("action", "ConvertUnionId"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/isv/convertUnionId"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ConvertUnionIdResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>用于提供给独立部署的一方应用转换unionId（白名单策略）</p>
     * 
     * @param request ConvertUnionIdRequest
     * @return ConvertUnionIdResponse
     */
    public ConvertUnionIdResponse convertUnionId(ConvertUnionIdRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ConvertUnionIdHeaders headers = new ConvertUnionIdHeaders();
        return this.convertUnionIdWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>创建电子签签署记录</p>
     * 
     * @param request CreateRecordRequest
     * @param headers CreateRecordHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateRecordResponse
     */
    public CreateRecordResponse createRecordWithOptions(CreateRecordRequest request, CreateRecordHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.attachmentList)) {
            body.put("attachmentList", request.attachmentList);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.deptId)) {
            body.put("deptId", request.deptId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fieldList)) {
            body.put("fieldList", request.fieldList);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.groupList)) {
            body.put("groupList", request.groupList);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.outerId)) {
            body.put("outerId", request.outerId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.remark)) {
            body.put("remark", request.remark);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signLastLegalEntityName)) {
            body.put("signLastLegalEntityName", request.signLastLegalEntityName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signLegalEntityName)) {
            body.put("signLegalEntityName", request.signLegalEntityName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signSource)) {
            body.put("signSource", request.signSource);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signStartUserId)) {
            body.put("signStartUserId", request.signStartUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signUserId)) {
            body.put("signUserId", request.signUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.templateId)) {
            body.put("templateId", request.templateId);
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
            new TeaPair("action", "CreateRecord"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/masters/signCenters/records"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateRecordResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>创建电子签签署记录</p>
     * 
     * @param request CreateRecordRequest
     * @return CreateRecordResponse
     */
    public CreateRecordResponse createRecord(CreateRecordRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateRecordHeaders headers = new CreateRecordHeaders();
        return this.createRecordWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>删除花名册自定义字段</p>
     * 
     * @param request DeleteCustomRosterFieldRequest
     * @param headers DeleteCustomRosterFieldHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return DeleteCustomRosterFieldResponse
     */
    public DeleteCustomRosterFieldResponse deleteCustomRosterFieldWithOptions(DeleteCustomRosterFieldRequest request, DeleteCustomRosterFieldHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.fieldCode)) {
            body.put("fieldCode", request.fieldCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.groupId)) {
            body.put("groupId", request.groupId);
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
            new TeaPair("action", "DeleteCustomRosterField"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/customRosterField/delete"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new DeleteCustomRosterFieldResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>删除花名册自定义字段</p>
     * 
     * @param request DeleteCustomRosterFieldRequest
     * @return DeleteCustomRosterFieldResponse
     */
    public DeleteCustomRosterFieldResponse deleteCustomRosterField(DeleteCustomRosterFieldRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        DeleteCustomRosterFieldHeaders headers = new DeleteCustomRosterFieldHeaders();
        return this.deleteCustomRosterFieldWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>删除花名册字段分组</p>
     * 
     * @param request DeleteRosterFieldFormRequest
     * @param headers DeleteRosterFieldFormHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return DeleteRosterFieldFormResponse
     */
    public DeleteRosterFieldFormResponse deleteRosterFieldFormWithOptions(DeleteRosterFieldFormRequest request, DeleteRosterFieldFormHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.formId)) {
            body.put("formId", request.formId);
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
            new TeaPair("action", "DeleteRosterFieldForm"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/rosterFieldForm/delete"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new DeleteRosterFieldFormResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>删除花名册字段分组</p>
     * 
     * @param request DeleteRosterFieldFormRequest
     * @return DeleteRosterFieldFormResponse
     */
    public DeleteRosterFieldFormResponse deleteRosterFieldForm(DeleteRosterFieldFormRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        DeleteRosterFieldFormHeaders headers = new DeleteRosterFieldFormHeaders();
        return this.deleteRosterFieldFormWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事设备市场管理</p>
     * 
     * @param request DeviceMarketManagerRequest
     * @param headers map
     * @param runtime runtime options for this request RuntimeOptions
     * @return DeviceMarketManagerResponse
     */
    public DeviceMarketManagerResponse deviceMarketManagerWithOptions(DeviceMarketManagerRequest request, java.util.Map<String, String> headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", headers)
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "DeviceMarketManager"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/device/market/manager"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "Anonymous"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new DeviceMarketManagerResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事设备市场管理</p>
     * 
     * @param request DeviceMarketManagerRequest
     * @return DeviceMarketManagerResponse
     */
    public DeviceMarketManagerResponse deviceMarketManager(DeviceMarketManagerRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        java.util.Map<String, String> headers = new java.util.HashMap<>();
        return this.deviceMarketManagerWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事设备定向管理接口</p>
     * 
     * @param request DeviceMarketOrderManagerRequest
     * @param headers map
     * @param runtime runtime options for this request RuntimeOptions
     * @return DeviceMarketOrderManagerResponse
     */
    public DeviceMarketOrderManagerResponse deviceMarketOrderManagerWithOptions(DeviceMarketOrderManagerRequest request, java.util.Map<String, String> headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", headers)
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "DeviceMarketOrderManager"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/device/market/order/manager"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "Anonymous"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new DeviceMarketOrderManagerResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事设备定向管理接口</p>
     * 
     * @param request DeviceMarketOrderManagerRequest
     * @return DeviceMarketOrderManagerResponse
     */
    public DeviceMarketOrderManagerResponse deviceMarketOrderManager(DeviceMarketOrderManagerRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        java.util.Map<String, String> headers = new java.util.HashMap<>();
        return this.deviceMarketOrderManagerWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>e签宝专有查询证件接口</p>
     * 
     * @param request ECertQueryRequest
     * @param headers ECertQueryHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ECertQueryResponse
     */
    public ECertQueryResponse eCertQueryWithOptions(ECertQueryRequest request, ECertQueryHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.userId)) {
            query.put("userId", request.userId);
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
            new TeaPair("action", "ECertQuery"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/eCerts"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "json"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ECertQueryResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>e签宝专有查询证件接口</p>
     * 
     * @param request ECertQueryRequest
     * @return ECertQueryResponse
     */
    public ECertQueryResponse eCertQuery(ECertQueryRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ECertQueryHeaders headers = new ECertQueryHeaders();
        return this.eCertQueryWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>加入待离职</p>
     * 
     * @param request EmpStartDismissionRequest
     * @param headers EmpStartDismissionHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return EmpStartDismissionResponse
     */
    public EmpStartDismissionResponse empStartDismissionWithOptions(EmpStartDismissionRequest request, EmpStartDismissionHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.lastWorkDate)) {
            body.put("lastWorkDate", request.lastWorkDate);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.partner)) {
            body.put("partner", request.partner);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.remark)) {
            body.put("remark", request.remark);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.terminationReasonPassive)) {
            body.put("terminationReasonPassive", request.terminationReasonPassive);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.terminationReasonVoluntary)) {
            body.put("terminationReasonVoluntary", request.terminationReasonVoluntary);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.toHireBlackList)) {
            body.put("toHireBlackList", request.toHireBlackList);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.toHireDismissionTalent)) {
            body.put("toHireDismissionTalent", request.toHireDismissionTalent);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.toHrmBlackList)) {
            body.put("toHrmBlackList", request.toHrmBlackList);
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
            new TeaPair("action", "EmpStartDismission"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/pendingDismission/start"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new EmpStartDismissionResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>加入待离职</p>
     * 
     * @param request EmpStartDismissionRequest
     * @return EmpStartDismissionResponse
     */
    public EmpStartDismissionResponse empStartDismission(EmpStartDismissionRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        EmpStartDismissionHeaders headers = new EmpStartDismissionHeaders();
        return this.empStartDismissionWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事员工档案附件更新</p>
     * 
     * @param request EmployeeAttachmentUpdateRequest
     * @param headers EmployeeAttachmentUpdateHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return EmployeeAttachmentUpdateResponse
     */
    public EmployeeAttachmentUpdateResponse employeeAttachmentUpdateWithOptions(EmployeeAttachmentUpdateRequest request, EmployeeAttachmentUpdateHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.appAgentId)) {
            query.put("appAgentId", request.appAgentId);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.fieldCode)) {
            body.put("fieldCode", request.fieldCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fileSuffix)) {
            body.put("fileSuffix", request.fileSuffix);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.mediaId)) {
            body.put("mediaId", request.mediaId);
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
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query)),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "EmployeeAttachmentUpdate"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/employees/attachments"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new EmployeeAttachmentUpdateResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事员工档案附件更新</p>
     * 
     * @param request EmployeeAttachmentUpdateRequest
     * @return EmployeeAttachmentUpdateResponse
     */
    public EmployeeAttachmentUpdateResponse employeeAttachmentUpdate(EmployeeAttachmentUpdateRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        EmployeeAttachmentUpdateHeaders headers = new EmployeeAttachmentUpdateHeaders();
        return this.employeeAttachmentUpdateWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>人事高级合同管理回退</p>
     * 
     * @param request EsignRollbackRequest
     * @param headers EsignRollbackHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return EsignRollbackResponse
     */
    public EsignRollbackResponse esignRollbackWithOptions(EsignRollbackRequest request, EsignRollbackHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.optUserId)) {
            query.put("optUserId", request.optUserId);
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
            new TeaPair("action", "EsignRollback"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/contracts/esign/rollback"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new EsignRollbackResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>人事高级合同管理回退</p>
     * 
     * @param request EsignRollbackRequest
     * @return EsignRollbackResponse
     */
    public EsignRollbackResponse esignRollback(EsignRollbackRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        EsignRollbackHeaders headers = new EsignRollbackHeaders();
        return this.esignRollbackWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取所有离职原因</p>
     * 
     * @param request GetAllDismissionReasonsRequest
     * @param headers GetAllDismissionReasonsHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetAllDismissionReasonsResponse
     */
    public GetAllDismissionReasonsResponse getAllDismissionReasonsWithOptions(GetAllDismissionReasonsRequest request, GetAllDismissionReasonsHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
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
            new TeaPair("action", "GetAllDismissionReasons"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/dismission/reasons"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetAllDismissionReasonsResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取所有离职原因</p>
     * 
     * @param request GetAllDismissionReasonsRequest
     * @return GetAllDismissionReasonsResponse
     */
    public GetAllDismissionReasonsResponse getAllDismissionReasons(GetAllDismissionReasonsRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetAllDismissionReasonsHeaders headers = new GetAllDismissionReasonsHeaders();
        return this.getAllDismissionReasonsWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取离职记录</p>
     * 
     * @param request GetDismissionRecordRequest
     * @param headers GetDismissionRecordHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetDismissionRecordResponse
     */
    public GetDismissionRecordResponse getDismissionRecordWithOptions(GetDismissionRecordRequest request, GetDismissionRecordHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.size)) {
            query.put("size", request.size);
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
            new TeaPair("action", "GetDismissionRecord"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/dismission/record/get"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetDismissionRecordResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取离职记录</p>
     * 
     * @param request GetDismissionRecordRequest
     * @return GetDismissionRecordResponse
     */
    public GetDismissionRecordResponse getDismissionRecord(GetDismissionRecordRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetDismissionRecordHeaders headers = new GetDismissionRecordHeaders();
        return this.getDismissionRecordWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取员工花名册指定字段的信息，支持明细分组字段</p>
     * 
     * @param request GetEmployeeRosterByFieldRequest
     * @param headers GetEmployeeRosterByFieldHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetEmployeeRosterByFieldResponse
     */
    public GetEmployeeRosterByFieldResponse getEmployeeRosterByFieldWithOptions(GetEmployeeRosterByFieldRequest request, GetEmployeeRosterByFieldHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.appAgentId)) {
            body.put("appAgentId", request.appAgentId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fieldFilterList)) {
            body.put("fieldFilterList", request.fieldFilterList);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.text2SelectConvert)) {
            body.put("text2SelectConvert", request.text2SelectConvert);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.userIdList)) {
            body.put("userIdList", request.userIdList);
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
            new TeaPair("action", "GetEmployeeRosterByField"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/rosters/lists/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetEmployeeRosterByFieldResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取员工花名册指定字段的信息，支持明细分组字段</p>
     * 
     * @param request GetEmployeeRosterByFieldRequest
     * @return GetEmployeeRosterByFieldResponse
     */
    public GetEmployeeRosterByFieldResponse getEmployeeRosterByField(GetEmployeeRosterByFieldRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetEmployeeRosterByFieldHeaders headers = new GetEmployeeRosterByFieldHeaders();
        return this.getEmployeeRosterByFieldWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询文件模板列表及文件模板内花名册字段</p>
     * 
     * @param request GetFileTemplateListRequest
     * @param headers GetFileTemplateListHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetFileTemplateListResponse
     */
    public GetFileTemplateListResponse getFileTemplateListWithOptions(GetFileTemplateListRequest request, GetFileTemplateListHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            body.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            body.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signSource)) {
            body.put("signSource", request.signSource);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.templateStatus)) {
            body.put("templateStatus", request.templateStatus);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.templateTypeList)) {
            body.put("templateTypeList", request.templateTypeList);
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
            new TeaPair("action", "GetFileTemplateList"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/masters/fileTemplates/lists/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetFileTemplateListResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询文件模板列表及文件模板内花名册字段</p>
     * 
     * @param request GetFileTemplateListRequest
     * @return GetFileTemplateListResponse
     */
    public GetFileTemplateListResponse getFileTemplateList(GetFileTemplateListRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetFileTemplateListHeaders headers = new GetFileTemplateListHeaders();
        return this.getFileTemplateListWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>通过签署记录id查询指定的电子签署记录</p>
     * 
     * @param request GetSignRecordByIdRequest
     * @param headers GetSignRecordByIdHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetSignRecordByIdResponse
     */
    public GetSignRecordByIdResponse getSignRecordByIdWithOptions(GetSignRecordByIdRequest request, GetSignRecordByIdHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", request.body)
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "GetSignRecordById"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/masters/signCenters/records/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetSignRecordByIdResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>通过签署记录id查询指定的电子签署记录</p>
     * 
     * @param request GetSignRecordByIdRequest
     * @return GetSignRecordByIdResponse
     */
    public GetSignRecordByIdResponse getSignRecordById(GetSignRecordByIdRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetSignRecordByIdHeaders headers = new GetSignRecordByIdHeaders();
        return this.getSignRecordByIdWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询指定用户的电子签署记录，并返回签署记录的基本数据及已签署完成的文件预览地址</p>
     * 
     * @param request GetSignRecordByUserIdRequest
     * @param headers GetSignRecordByUserIdHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetSignRecordByUserIdResponse
     */
    public GetSignRecordByUserIdResponse getSignRecordByUserIdWithOptions(GetSignRecordByUserIdRequest request, GetSignRecordByUserIdHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            body.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            body.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signStatus)) {
            body.put("signStatus", request.signStatus);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signUserId)) {
            body.put("signUserId", request.signUserId);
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
            new TeaPair("action", "GetSignRecordByUserId"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/masters/signCenters/users/records/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetSignRecordByUserIdResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询指定用户的电子签署记录，并返回签署记录的基本数据及已签署完成的文件预览地址</p>
     * 
     * @param request GetSignRecordByUserIdRequest
     * @return GetSignRecordByUserIdResponse
     */
    public GetSignRecordByUserIdResponse getSignRecordByUserId(GetSignRecordByUserIdRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetSignRecordByUserIdHeaders headers = new GetSignRecordByUserIdHeaders();
        return this.getSignRecordByUserIdWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询指定outerId的电子签署记录详情</p>
     * 
     * @param request GetUserSignedRecordsByOuterIdRequest
     * @param headers GetUserSignedRecordsByOuterIdHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetUserSignedRecordsByOuterIdResponse
     */
    public GetUserSignedRecordsByOuterIdResponse getUserSignedRecordsByOuterIdWithOptions(GetUserSignedRecordsByOuterIdRequest request, GetUserSignedRecordsByOuterIdHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, String> realHeaders = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(headers.commonHeaders)) {
            realHeaders = headers.commonHeaders;
        }

        if (!com.aliyun.teautil.Common.isUnset(headers.xAcsDingtalkAccessToken)) {
            realHeaders.put("x-acs-dingtalk-access-token", com.aliyun.teautil.Common.toJSONString(headers.xAcsDingtalkAccessToken));
        }

        com.aliyun.teaopenapi.models.OpenApiRequest req = com.aliyun.teaopenapi.models.OpenApiRequest.build(TeaConverter.buildMap(
            new TeaPair("headers", realHeaders),
            new TeaPair("body", request.body)
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "GetUserSignedRecordsByOuterId"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/masters/signCenters/outerIds/records/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetUserSignedRecordsByOuterIdResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询指定outerId的电子签署记录详情</p>
     * 
     * @param request GetUserSignedRecordsByOuterIdRequest
     * @return GetUserSignedRecordsByOuterIdResponse
     */
    public GetUserSignedRecordsByOuterIdResponse getUserSignedRecordsByOuterId(GetUserSignedRecordsByOuterIdRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetUserSignedRecordsByOuterIdHeaders headers = new GetUserSignedRecordsByOuterIdHeaders();
        return this.getUserSignedRecordsByOuterIdWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事权限查询</p>
     * 
     * @param request HrmAuthResourcesQueryRequest
     * @param headers HrmAuthResourcesQueryHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return HrmAuthResourcesQueryResponse
     */
    public HrmAuthResourcesQueryResponse hrmAuthResourcesQueryWithOptions(HrmAuthResourcesQueryRequest request, HrmAuthResourcesQueryHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.authResourceIds)) {
            body.put("authResourceIds", request.authResourceIds);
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
            new TeaPair("action", "HrmAuthResourcesQuery"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/authResources/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new HrmAuthResourcesQueryResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事权限查询</p>
     * 
     * @param request HrmAuthResourcesQueryRequest
     * @return HrmAuthResourcesQueryResponse
     */
    public HrmAuthResourcesQueryResponse hrmAuthResourcesQuery(HrmAuthResourcesQueryRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        HrmAuthResourcesQueryHeaders headers = new HrmAuthResourcesQueryHeaders();
        return this.hrmAuthResourcesQueryWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事权益查询</p>
     * 
     * @param request HrmBenefitQueryRequest
     * @param headers HrmBenefitQueryHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return HrmBenefitQueryResponse
     */
    public HrmBenefitQueryResponse hrmBenefitQueryWithOptions(HrmBenefitQueryRequest request, HrmBenefitQueryHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.benefitCodes)) {
            body.put("benefitCodes", request.benefitCodes);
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
            new TeaPair("action", "HrmBenefitQuery"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/benefits/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new HrmBenefitQueryResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事权益查询</p>
     * 
     * @param request HrmBenefitQueryRequest
     * @return HrmBenefitQueryResponse
     */
    public HrmBenefitQueryResponse hrmBenefitQuery(HrmBenefitQueryRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        HrmBenefitQueryHeaders headers = new HrmBenefitQueryHeaders();
        return this.hrmBenefitQueryWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询企业配置信息</p>
     * 
     * @param request HrmCorpConfigQueryRequest
     * @param headers HrmCorpConfigQueryHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return HrmCorpConfigQueryResponse
     */
    public HrmCorpConfigQueryResponse hrmCorpConfigQueryWithOptions(HrmCorpConfigQueryRequest request, HrmCorpConfigQueryHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.subType)) {
            body.put("subType", request.subType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.type)) {
            body.put("type", request.type);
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
            new TeaPair("action", "HrmCorpConfigQuery"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/corp/configs/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new HrmCorpConfigQueryResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询企业配置信息</p>
     * 
     * @param request HrmCorpConfigQueryRequest
     * @return HrmCorpConfigQueryResponse
     */
    public HrmCorpConfigQueryResponse hrmCorpConfigQuery(HrmCorpConfigQueryRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        HrmCorpConfigQueryHeaders headers = new HrmCorpConfigQueryHeaders();
        return this.hrmCorpConfigQueryWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事邮件发送</p>
     * 
     * @param request HrmMailSendRequest
     * @param headers HrmMailSendHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return HrmMailSendResponse
     */
    public HrmMailSendResponse hrmMailSendWithOptions(HrmMailSendRequest request, HrmMailSendHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.mail)) {
            body.put("mail", request.mail);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.operator)) {
            body.put("operator", request.operator);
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
            new TeaPair("action", "HrmMailSend"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/mails/send"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new HrmMailSendResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事邮件发送</p>
     * 
     * @param request HrmMailSendRequest
     * @return HrmMailSendResponse
     */
    public HrmMailSendResponse hrmMailSend(HrmMailSendRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        HrmMailSendHeaders headers = new HrmMailSendHeaders();
        return this.hrmMailSendWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>人事2.0支持Moka事件转发</p>
     * 
     * @param request HrmMokaEventRequest
     * @param headers HrmMokaEventHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return HrmMokaEventResponse
     */
    public HrmMokaEventResponse hrmMokaEventWithOptions(HrmMokaEventRequest request, HrmMokaEventHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizId)) {
            body.put("bizId", request.bizId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.content)) {
            body.put("content", request.content);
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
            new TeaPair("action", "HrmMokaEvent"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/moka/events/forward"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new HrmMokaEventResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>人事2.0支持Moka事件转发</p>
     * 
     * @param request HrmMokaEventRequest
     * @return HrmMokaEventResponse
     */
    public HrmMokaEventResponse hrmMokaEvent(HrmMokaEventRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        HrmMokaEventHeaders headers = new HrmMokaEventHeaders();
        return this.hrmMokaEventWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>人事2.0支持Moka接口转发</p>
     * 
     * @param request HrmMokaOapiRequest
     * @param headers HrmMokaOapiHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return HrmMokaOapiResponse
     */
    public HrmMokaOapiResponse hrmMokaOapiWithOptions(HrmMokaOapiRequest request, HrmMokaOapiHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.apiCode)) {
            body.put("apiCode", request.apiCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.params)) {
            body.put("params", request.params);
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
            new TeaPair("action", "HrmMokaOapi"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/moka/forward"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new HrmMokaOapiResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>人事2.0支持Moka接口转发</p>
     * 
     * @param request HrmMokaOapiRequest
     * @return HrmMokaOapiResponse
     */
    public HrmMokaOapiResponse hrmMokaOapi(HrmMokaOapiRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        HrmMokaOapiHeaders headers = new HrmMokaOapiHeaders();
        return this.hrmMokaOapiWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事转正接口</p>
     * 
     * @param request HrmProcessRegularRequest
     * @param headers HrmProcessRegularHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return HrmProcessRegularResponse
     */
    public HrmProcessRegularResponse hrmProcessRegularWithOptions(HrmProcessRegularRequest request, HrmProcessRegularHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.operationId)) {
            body.put("operationId", request.operationId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.regularDate)) {
            body.put("regularDate", request.regularDate);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.remark)) {
            body.put("remark", request.remark);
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
            new TeaPair("action", "HrmProcessRegular"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/processes/regulars/become"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new HrmProcessRegularResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事转正接口</p>
     * 
     * @param request HrmProcessRegularRequest
     * @return HrmProcessRegularResponse
     */
    public HrmProcessRegularResponse hrmProcessRegular(HrmProcessRegularRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        HrmProcessRegularHeaders headers = new HrmProcessRegularHeaders();
        return this.hrmProcessRegularWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事离职和交接接口</p>
     * 
     * @param request HrmProcessTerminationAndHandoverRequest
     * @param headers HrmProcessTerminationAndHandoverHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return HrmProcessTerminationAndHandoverResponse
     */
    public HrmProcessTerminationAndHandoverResponse hrmProcessTerminationAndHandoverWithOptions(HrmProcessTerminationAndHandoverRequest request, HrmProcessTerminationAndHandoverHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.aflowHandOverUserId)) {
            body.put("aflowHandOverUserId", request.aflowHandOverUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.dingPanHandoverUserId)) {
            body.put("dingPanHandoverUserId", request.dingPanHandoverUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.directSubordinatesHandoverUserId)) {
            body.put("directSubordinatesHandoverUserId", request.directSubordinatesHandoverUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.dismissionMemo)) {
            body.put("dismissionMemo", request.dismissionMemo);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.dismissionReason)) {
            body.put("dismissionReason", request.dismissionReason);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.docNoteHandoverUserId)) {
            body.put("docNoteHandoverUserId", request.docNoteHandoverUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.lastWorkDate)) {
            body.put("lastWorkDate", request.lastWorkDate);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.minutesHandoverUserId)) {
            body.put("minutesHandoverUserId", request.minutesHandoverUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.optUserId)) {
            body.put("optUserId", request.optUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.permissionHandoverUserId)) {
            body.put("permissionHandoverUserId", request.permissionHandoverUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.terminationReasonPassive)) {
            body.put("terminationReasonPassive", request.terminationReasonPassive);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.terminationReasonVoluntary)) {
            body.put("terminationReasonVoluntary", request.terminationReasonVoluntary);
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
            new TeaPair("action", "HrmProcessTerminationAndHandover"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/processes/terminateAndHandOver"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new HrmProcessTerminationAndHandoverResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事离职和交接接口</p>
     * 
     * @param request HrmProcessTerminationAndHandoverRequest
     * @return HrmProcessTerminationAndHandoverResponse
     */
    public HrmProcessTerminationAndHandoverResponse hrmProcessTerminationAndHandover(HrmProcessTerminationAndHandoverRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        HrmProcessTerminationAndHandoverHeaders headers = new HrmProcessTerminationAndHandoverHeaders();
        return this.hrmProcessTerminationAndHandoverWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事调岗接口</p>
     * 
     * @param request HrmProcessTransferRequest
     * @param headers HrmProcessTransferHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return HrmProcessTransferResponse
     */
    public HrmProcessTransferResponse hrmProcessTransferWithOptions(HrmProcessTransferRequest request, HrmProcessTransferHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.deptIdsAfterTransfer)) {
            body.put("deptIdsAfterTransfer", request.deptIdsAfterTransfer);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.jobIdAfterTransfer)) {
            body.put("jobIdAfterTransfer", request.jobIdAfterTransfer);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.mainDeptIdAfterTransfer)) {
            body.put("mainDeptIdAfterTransfer", request.mainDeptIdAfterTransfer);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.operateUserId)) {
            body.put("operateUserId", request.operateUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.positionIdAfterTransfer)) {
            body.put("positionIdAfterTransfer", request.positionIdAfterTransfer);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.positionLevelAfterTransfer)) {
            body.put("positionLevelAfterTransfer", request.positionLevelAfterTransfer);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.positionNameAfterTransfer)) {
            body.put("positionNameAfterTransfer", request.positionNameAfterTransfer);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.rankIdAfterTransfer)) {
            body.put("rankIdAfterTransfer", request.rankIdAfterTransfer);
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
            new TeaPair("action", "HrmProcessTransfer"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/processes/transfer"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new HrmProcessTransferResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事调岗接口</p>
     * 
     * @param request HrmProcessTransferRequest
     * @return HrmProcessTransferResponse
     */
    public HrmProcessTransferResponse hrmProcessTransfer(HrmProcessTransferRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        HrmProcessTransferHeaders headers = new HrmProcessTransferHeaders();
        return this.hrmProcessTransferWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>修改员工最后一次离职信息</p>
     * 
     * @param request HrmProcessUpdateTerminationInfoRequest
     * @param headers HrmProcessUpdateTerminationInfoHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return HrmProcessUpdateTerminationInfoResponse
     */
    public HrmProcessUpdateTerminationInfoResponse hrmProcessUpdateTerminationInfoWithOptions(HrmProcessUpdateTerminationInfoRequest request, HrmProcessUpdateTerminationInfoHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.dismissionMemo)) {
            body.put("dismissionMemo", request.dismissionMemo);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.lastWorkDate)) {
            body.put("lastWorkDate", request.lastWorkDate);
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
            new TeaPair("action", "HrmProcessUpdateTerminationInfo"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/processes/employees/terminations"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new HrmProcessUpdateTerminationInfoResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>修改员工最后一次离职信息</p>
     * 
     * @param request HrmProcessUpdateTerminationInfoRequest
     * @return HrmProcessUpdateTerminationInfoResponse
     */
    public HrmProcessUpdateTerminationInfoResponse hrmProcessUpdateTerminationInfo(HrmProcessUpdateTerminationInfoRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        HrmProcessUpdateTerminationInfoHeaders headers = new HrmProcessUpdateTerminationInfoHeaders();
        return this.hrmProcessUpdateTerminationInfoWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事pts能力调用</p>
     * 
     * @param request HrmPtsServiceRequest
     * @param headers HrmPtsServiceHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return HrmPtsServiceResponse
     */
    public HrmPtsServiceResponse hrmPtsServiceWithOptions(HrmPtsServiceRequest request, HrmPtsServiceHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.env)) {
            body.put("env", request.env);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.method)) {
            body.put("method", request.method);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.outerId)) {
            body.put("outerId", request.outerId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.params)) {
            body.put("params", request.params);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.path)) {
            body.put("path", request.path);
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
            new TeaPair("action", "HrmPtsService"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/pts/request"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new HrmPtsServiceResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事pts能力调用</p>
     * 
     * @param request HrmPtsServiceRequest
     * @return HrmPtsServiceResponse
     */
    public HrmPtsServiceResponse hrmPtsService(HrmPtsServiceRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        HrmPtsServiceHeaders headers = new HrmPtsServiceHeaders();
        return this.hrmPtsServiceWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>作废签署记录</p>
     * 
     * @param request InvalidSignRecordsRequest
     * @param headers InvalidSignRecordsHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return InvalidSignRecordsResponse
     */
    public InvalidSignRecordsResponse invalidSignRecordsWithOptions(InvalidSignRecordsRequest request, InvalidSignRecordsHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.invalidUserId)) {
            body.put("invalidUserId", request.invalidUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signRecordIds)) {
            body.put("signRecordIds", request.signRecordIds);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.statusRemark)) {
            body.put("statusRemark", request.statusRemark);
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
            new TeaPair("action", "InvalidSignRecords"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/masters/signCenters/records/invalid"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new InvalidSignRecordsResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>作废签署记录</p>
     * 
     * @param request InvalidSignRecordsRequest
     * @return InvalidSignRecordsResponse
     */
    public InvalidSignRecordsResponse invalidSignRecords(InvalidSignRecordsRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        InvalidSignRecordsHeaders headers = new InvalidSignRecordsHeaders();
        return this.invalidSignRecordsWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事主数据删除服务</p>
     * 
     * @param request MasterDataDeleteRequest
     * @param headers MasterDataDeleteHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return MasterDataDeleteResponse
     */
    public MasterDataDeleteResponse masterDataDeleteWithOptions(MasterDataDeleteRequest request, MasterDataDeleteHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.tenantId)) {
            query.put("tenantId", request.tenantId);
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
            new TeaPair("body", com.aliyun.teautil.Common.toArray(request.body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "MasterDataDelete"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/masters/datas/batchRemove"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new MasterDataDeleteResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事主数据删除服务</p>
     * 
     * @param request MasterDataDeleteRequest
     * @return MasterDataDeleteResponse
     */
    public MasterDataDeleteResponse masterDataDelete(MasterDataDeleteRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        MasterDataDeleteHeaders headers = new MasterDataDeleteHeaders();
        return this.masterDataDeleteWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事主数据查询服务</p>
     * 
     * @param request MasterDataQueryRequest
     * @param headers MasterDataQueryHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return MasterDataQueryResponse
     */
    public MasterDataQueryResponse masterDataQueryWithOptions(MasterDataQueryRequest request, MasterDataQueryHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizUK)) {
            body.put("bizUK", request.bizUK);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            body.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            body.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.optUserId)) {
            body.put("optUserId", request.optUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.queryParams)) {
            body.put("queryParams", request.queryParams);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.relationIds)) {
            body.put("relationIds", request.relationIds);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.scopeCode)) {
            body.put("scopeCode", request.scopeCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.tenantId)) {
            body.put("tenantId", request.tenantId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.viewEntityCode)) {
            body.put("viewEntityCode", request.viewEntityCode);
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
            new TeaPair("action", "MasterDataQuery"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/masters/datas/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new MasterDataQueryResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事主数据查询服务</p>
     * 
     * @param request MasterDataQueryRequest
     * @return MasterDataQueryResponse
     */
    public MasterDataQueryResponse masterDataQuery(MasterDataQueryRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        MasterDataQueryHeaders headers = new MasterDataQueryHeaders();
        return this.masterDataQueryWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事主数据保存服务</p>
     * 
     * @param request MasterDataSaveRequest
     * @param headers MasterDataSaveHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return MasterDataSaveResponse
     */
    public MasterDataSaveResponse masterDataSaveWithOptions(MasterDataSaveRequest request, MasterDataSaveHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.tenantId)) {
            query.put("tenantId", request.tenantId);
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
            new TeaPair("body", com.aliyun.teautil.Common.toArray(request.body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "MasterDataSave"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/masters/datas/save"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new MasterDataSaveResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事主数据保存服务</p>
     * 
     * @param request MasterDataSaveRequest
     * @return MasterDataSaveResponse
     */
    public MasterDataSaveResponse masterDataSave(MasterDataSaveRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        MasterDataSaveHeaders headers = new MasterDataSaveHeaders();
        return this.masterDataSaveWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>主数据中拥有某个领域数据的租户信息查询</p>
     * 
     * @param request MasterDataTenantQueyRequest
     * @param headers MasterDataTenantQueyHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return MasterDataTenantQueyResponse
     */
    public MasterDataTenantQueyResponse masterDataTenantQueyWithOptions(MasterDataTenantQueyRequest request, MasterDataTenantQueyHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.entityCode)) {
            query.put("entityCode", request.entityCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.scopeCode)) {
            query.put("scopeCode", request.scopeCode);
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
            new TeaPair("action", "MasterDataTenantQuey"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/masters/tenants"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new MasterDataTenantQueyResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>主数据中拥有某个领域数据的租户信息查询</p>
     * 
     * @param request MasterDataTenantQueyRequest
     * @return MasterDataTenantQueyResponse
     */
    public MasterDataTenantQueyResponse masterDataTenantQuey(MasterDataTenantQueyRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        MasterDataTenantQueyHeaders headers = new MasterDataTenantQueyHeaders();
        return this.masterDataTenantQueyWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事主数据根据ID获取</p>
     * 
     * @param request MasterDatasGetRequest
     * @param headers MasterDatasGetHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return MasterDatasGetResponse
     */
    public MasterDatasGetResponse masterDatasGetWithOptions(MasterDatasGetRequest request, MasterDatasGetHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.objId)) {
            body.put("objId", request.objId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.scopeCode)) {
            body.put("scopeCode", request.scopeCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.tenantId)) {
            body.put("tenantId", request.tenantId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.viewEntityCode)) {
            body.put("viewEntityCode", request.viewEntityCode);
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
            new TeaPair("action", "MasterDatasGet"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/masterDatas/objects/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new MasterDatasGetResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事主数据根据ID获取</p>
     * 
     * @param request MasterDatasGetRequest
     * @return MasterDatasGetResponse
     */
    public MasterDatasGetResponse masterDatasGet(MasterDatasGetRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        MasterDatasGetHeaders headers = new MasterDatasGetHeaders();
        return this.masterDatasGetWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事主数据查询服务</p>
     * 
     * @param request MasterDatasQueryRequest
     * @param headers MasterDatasQueryHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return MasterDatasQueryResponse
     */
    public MasterDatasQueryResponse masterDatasQueryWithOptions(MasterDatasQueryRequest request, MasterDatasQueryHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizUK)) {
            body.put("bizUK", request.bizUK);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            body.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            body.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.queryParams)) {
            body.put("queryParams", request.queryParams);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.relationIds)) {
            body.put("relationIds", request.relationIds);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.scopeCode)) {
            body.put("scopeCode", request.scopeCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.tenantId)) {
            body.put("tenantId", request.tenantId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.viewEntityCode)) {
            body.put("viewEntityCode", request.viewEntityCode);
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
            new TeaPair("action", "MasterDatasQuery"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/masterDatas/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new MasterDatasQueryResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事主数据查询服务</p>
     * 
     * @param request MasterDatasQueryRequest
     * @return MasterDatasQueryResponse
     */
    public MasterDatasQueryResponse masterDatasQuery(MasterDatasQueryRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        MasterDatasQueryHeaders headers = new MasterDatasQueryHeaders();
        return this.masterDatasQueryWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>oem 老用户数据迁移时，开通oem 应用</p>
     * 
     * @param request OpenOemMicroAppRequest
     * @param headers OpenOemMicroAppHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return OpenOemMicroAppResponse
     */
    public OpenOemMicroAppResponse openOemMicroAppWithOptions(OpenOemMicroAppRequest request, OpenOemMicroAppHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.tenantId)) {
            query.put("tenantId", request.tenantId);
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
            new TeaPair("action", "OpenOemMicroApp"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/oem/microApps/open"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new OpenOemMicroAppResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>oem 老用户数据迁移时，开通oem 应用</p>
     * 
     * @param request OpenOemMicroAppRequest
     * @return OpenOemMicroAppResponse
     */
    public OpenOemMicroAppResponse openOemMicroApp(OpenOemMicroAppRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        OpenOemMicroAppHeaders headers = new OpenOemMicroAppHeaders();
        return this.openOemMicroAppWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>自定义入职流程数据查询</p>
     * 
     * @param request QueryCustomEntryProcessesRequest
     * @param headers QueryCustomEntryProcessesHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryCustomEntryProcessesResponse
     */
    public QueryCustomEntryProcessesResponse queryCustomEntryProcessesWithOptions(QueryCustomEntryProcessesRequest request, QueryCustomEntryProcessesHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.operateUserId)) {
            query.put("operateUserId", request.operateUserId);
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
            new TeaPair("action", "QueryCustomEntryProcesses"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/customEntryProcesses"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "json"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryCustomEntryProcessesResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>自定义入职流程数据查询</p>
     * 
     * @param request QueryCustomEntryProcessesRequest
     * @return QueryCustomEntryProcessesResponse
     */
    public QueryCustomEntryProcessesResponse queryCustomEntryProcesses(QueryCustomEntryProcessesRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryCustomEntryProcessesHeaders headers = new QueryCustomEntryProcessesHeaders();
        return this.queryCustomEntryProcessesWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询企业已离职员工列表</p>
     * 
     * @param request QueryDismissionStaffIdListRequest
     * @param headers QueryDismissionStaffIdListHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryDismissionStaffIdListResponse
     */
    public QueryDismissionStaffIdListResponse queryDismissionStaffIdListWithOptions(QueryDismissionStaffIdListRequest request, QueryDismissionStaffIdListHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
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
            new TeaPair("action", "QueryDismissionStaffIdList"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/employees/dismissions"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryDismissionStaffIdListResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询企业已离职员工列表</p>
     * 
     * @param request QueryDismissionStaffIdListRequest
     * @return QueryDismissionStaffIdListResponse
     */
    public QueryDismissionStaffIdListResponse queryDismissionStaffIdList(QueryDismissionStaffIdListRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryDismissionStaffIdListHeaders headers = new QueryDismissionStaffIdListHeaders();
        return this.queryDismissionStaffIdListWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>根据传入的staffId列表，批量查询员工的离职信息</p>
     * 
     * @param tmpReq QueryHrmEmployeeDismissionInfoRequest
     * @param headers QueryHrmEmployeeDismissionInfoHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryHrmEmployeeDismissionInfoResponse
     */
    public QueryHrmEmployeeDismissionInfoResponse queryHrmEmployeeDismissionInfoWithOptions(QueryHrmEmployeeDismissionInfoRequest tmpReq, QueryHrmEmployeeDismissionInfoHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(tmpReq);
        QueryHrmEmployeeDismissionInfoShrinkRequest request = new QueryHrmEmployeeDismissionInfoShrinkRequest();
        com.aliyun.openapiutil.Client.convert(tmpReq, request);
        if (!com.aliyun.teautil.Common.isUnset(tmpReq.userIdList)) {
            request.userIdListShrink = com.aliyun.openapiutil.Client.arrayToStringWithSpecifiedStyle(tmpReq.userIdList, "userIdList", "json");
        }

        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.userIdListShrink)) {
            query.put("userIdList", request.userIdListShrink);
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
            new TeaPair("action", "QueryHrmEmployeeDismissionInfo"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/employees/dimissionInfos"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryHrmEmployeeDismissionInfoResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>根据传入的staffId列表，批量查询员工的离职信息</p>
     * 
     * @param request QueryHrmEmployeeDismissionInfoRequest
     * @return QueryHrmEmployeeDismissionInfoResponse
     */
    public QueryHrmEmployeeDismissionInfoResponse queryHrmEmployeeDismissionInfo(QueryHrmEmployeeDismissionInfoRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryHrmEmployeeDismissionInfoHeaders headers = new QueryHrmEmployeeDismissionInfoHeaders();
        return this.queryHrmEmployeeDismissionInfoWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询企业的职级信息</p>
     * 
     * @param request QueryJobRanksRequest
     * @param headers QueryJobRanksHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryJobRanksResponse
     */
    public QueryJobRanksResponse queryJobRanksWithOptions(QueryJobRanksRequest request, QueryJobRanksHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.rankCategoryId)) {
            query.put("rankCategoryId", request.rankCategoryId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.rankCode)) {
            query.put("rankCode", request.rankCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.rankName)) {
            query.put("rankName", request.rankName);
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
            new TeaPair("action", "QueryJobRanks"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/jobRanks"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "json"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryJobRanksResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询企业的职级信息</p>
     * 
     * @param request QueryJobRanksRequest
     * @return QueryJobRanksResponse
     */
    public QueryJobRanksResponse queryJobRanks(QueryJobRanksRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryJobRanksHeaders headers = new QueryJobRanksHeaders();
        return this.queryJobRanksWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询企业职务信息</p>
     * 
     * @param request QueryJobsRequest
     * @param headers QueryJobsHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryJobsResponse
     */
    public QueryJobsResponse queryJobsWithOptions(QueryJobsRequest request, QueryJobsHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.jobName)) {
            query.put("jobName", request.jobName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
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
            new TeaPair("action", "QueryJobs"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/jobs"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "json"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryJobsResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询企业职务信息</p>
     * 
     * @param request QueryJobsRequest
     * @return QueryJobsResponse
     */
    public QueryJobsResponse queryJobs(QueryJobsRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryJobsHeaders headers = new QueryJobsHeaders();
        return this.queryJobsWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事查询微应用状态</p>
     * 
     * @param request QueryMicroAppStatusRequest
     * @param headers QueryMicroAppStatusHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryMicroAppStatusResponse
     */
    public QueryMicroAppStatusResponse queryMicroAppStatusWithOptions(QueryMicroAppStatusRequest request, QueryMicroAppStatusHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.tenantIdList)) {
            body.put("tenantIdList", request.tenantIdList);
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
            new TeaPair("action", "QueryMicroAppStatus"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/microApps/statuses/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryMicroAppStatusResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事查询微应用状态</p>
     * 
     * @param request QueryMicroAppStatusRequest
     * @return QueryMicroAppStatusResponse
     */
    public QueryMicroAppStatusResponse queryMicroAppStatus(QueryMicroAppStatusRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryMicroAppStatusHeaders headers = new QueryMicroAppStatusHeaders();
        return this.queryMicroAppStatusWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事查询微应用可见性</p>
     * 
     * @param request QueryMicroAppViewRequest
     * @param headers QueryMicroAppViewHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryMicroAppViewResponse
     */
    public QueryMicroAppViewResponse queryMicroAppViewWithOptions(QueryMicroAppViewRequest request, QueryMicroAppViewHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.tenantIdList)) {
            body.put("tenantIdList", request.tenantIdList);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.viewUserId)) {
            body.put("viewUserId", request.viewUserId);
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
            new TeaPair("action", "QueryMicroAppView"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/microApps/visibilities/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryMicroAppViewResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事查询微应用可见性</p>
     * 
     * @param request QueryMicroAppViewRequest
     * @return QueryMicroAppViewResponse
     */
    public QueryMicroAppViewResponse queryMicroAppView(QueryMicroAppViewRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryMicroAppViewHeaders headers = new QueryMicroAppViewHeaders();
        return this.queryMicroAppViewWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询企业职位版本</p>
     * 
     * @param request QueryPositionVersionRequest
     * @param headers QueryPositionVersionHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryPositionVersionResponse
     */
    public QueryPositionVersionResponse queryPositionVersionWithOptions(QueryPositionVersionRequest request, QueryPositionVersionHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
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
            new TeaPair("action", "QueryPositionVersion"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/positions/versions/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryPositionVersionResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询企业职位版本</p>
     * 
     * @param request QueryPositionVersionRequest
     * @return QueryPositionVersionResponse
     */
    public QueryPositionVersionResponse queryPositionVersion(QueryPositionVersionRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryPositionVersionHeaders headers = new QueryPositionVersionHeaders();
        return this.queryPositionVersionWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询企业职位信息</p>
     * 
     * @param request QueryPositionsRequest
     * @param headers QueryPositionsHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryPositionsResponse
     */
    public QueryPositionsResponse queryPositionsWithOptions(QueryPositionsRequest request, QueryPositionsHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.deptId)) {
            body.put("deptId", request.deptId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.inCategoryIds)) {
            body.put("inCategoryIds", request.inCategoryIds);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.inPositionIds)) {
            body.put("inPositionIds", request.inPositionIds);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.positionName)) {
            body.put("positionName", request.positionName);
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
            new TeaPair("action", "QueryPositions"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/positions/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryPositionsResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询企业职位信息</p>
     * 
     * @param request QueryPositionsRequest
     * @return QueryPositionsResponse
     */
    public QueryPositionsResponse queryPositions(QueryPositionsRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryPositionsHeaders headers = new QueryPositionsHeaders();
        return this.queryPositionsWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>撤回电子签署中的签署记录</p>
     * 
     * @param request RevokeSignRecordsRequest
     * @param headers RevokeSignRecordsHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return RevokeSignRecordsResponse
     */
    public RevokeSignRecordsResponse revokeSignRecordsWithOptions(RevokeSignRecordsRequest request, RevokeSignRecordsHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.revokeUserId)) {
            body.put("revokeUserId", request.revokeUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.signRecordIds)) {
            body.put("signRecordIds", request.signRecordIds);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.statusRemark)) {
            body.put("statusRemark", request.statusRemark);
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
            new TeaPair("action", "RevokeSignRecords"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/masters/signCenters/records/revoke"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new RevokeSignRecordsResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>撤回电子签署中的签署记录</p>
     * 
     * @param request RevokeSignRecordsRequest
     * @return RevokeSignRecordsResponse
     */
    public RevokeSignRecordsResponse revokeSignRecords(RevokeSignRecordsRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        RevokeSignRecordsHeaders headers = new RevokeSignRecordsHeaders();
        return this.revokeSignRecordsWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>撤销待离职</p>
     * 
     * @param request RevokeTerminationRequest
     * @param headers RevokeTerminationHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return RevokeTerminationResponse
     */
    public RevokeTerminationResponse revokeTerminationWithOptions(RevokeTerminationRequest request, RevokeTerminationHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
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
            new TeaPair("action", "RevokeTermination"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/pendingDismission/revoke"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new RevokeTerminationResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>撤销待离职</p>
     * 
     * @param request RevokeTerminationRequest
     * @return RevokeTerminationResponse
     */
    public RevokeTerminationResponse revokeTermination(RevokeTerminationRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        RevokeTerminationHeaders headers = new RevokeTerminationHeaders();
        return this.revokeTerminationWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询花名册中有权限的字段列表</p>
     * 
     * @param request RosterMetaAvailableFieldListRequest
     * @param headers RosterMetaAvailableFieldListHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return RosterMetaAvailableFieldListResponse
     */
    public RosterMetaAvailableFieldListResponse rosterMetaAvailableFieldListWithOptions(RosterMetaAvailableFieldListRequest request, RosterMetaAvailableFieldListHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.appAgentId)) {
            query.put("appAgentId", request.appAgentId);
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
            new TeaPair("action", "RosterMetaAvailableFieldList"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/rosters/meta/authorities/fields"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new RosterMetaAvailableFieldListResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询花名册中有权限的字段列表</p>
     * 
     * @param request RosterMetaAvailableFieldListRequest
     * @return RosterMetaAvailableFieldListResponse
     */
    public RosterMetaAvailableFieldListResponse rosterMetaAvailableFieldList(RosterMetaAvailableFieldListRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        RosterMetaAvailableFieldListHeaders headers = new RosterMetaAvailableFieldListHeaders();
        return this.rosterMetaAvailableFieldListWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事花名册字段选项修改</p>
     * 
     * @param request RosterMetaFieldOptionsUpdateRequest
     * @param headers RosterMetaFieldOptionsUpdateHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return RosterMetaFieldOptionsUpdateResponse
     */
    public RosterMetaFieldOptionsUpdateResponse rosterMetaFieldOptionsUpdateWithOptions(RosterMetaFieldOptionsUpdateRequest request, RosterMetaFieldOptionsUpdateHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.appAgentId)) {
            query.put("appAgentId", request.appAgentId);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.fieldCode)) {
            body.put("fieldCode", request.fieldCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.groupId)) {
            body.put("groupId", request.groupId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.labels)) {
            body.put("labels", request.labels);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.modifyType)) {
            body.put("modifyType", request.modifyType);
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
            new TeaPair("action", "RosterMetaFieldOptionsUpdate"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/rosters/meta/fields/options"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new RosterMetaFieldOptionsUpdateResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事花名册字段选项修改</p>
     * 
     * @param request RosterMetaFieldOptionsUpdateRequest
     * @return RosterMetaFieldOptionsUpdateResponse
     */
    public RosterMetaFieldOptionsUpdateResponse rosterMetaFieldOptionsUpdate(RosterMetaFieldOptionsUpdateRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        RosterMetaFieldOptionsUpdateHeaders headers = new RosterMetaFieldOptionsUpdateHeaders();
        return this.rosterMetaFieldOptionsUpdateWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>ISV发送卡片消息</p>
     * 
     * @param request SendIsvCardMessageRequest
     * @param headers SendIsvCardMessageHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SendIsvCardMessageResponse
     */
    public SendIsvCardMessageResponse sendIsvCardMessageWithOptions(SendIsvCardMessageRequest request, SendIsvCardMessageHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.agentId)) {
            query.put("agentId", request.agentId);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizId)) {
            body.put("bizId", request.bizId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.messageType)) {
            body.put("messageType", request.messageType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.receiverUserIds)) {
            body.put("receiverUserIds", request.receiverUserIds);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sceneType)) {
            body.put("sceneType", request.sceneType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.scope)) {
            body.put("scope", request.scope);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.senderUserId)) {
            body.put("senderUserId", request.senderUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.valueMap)) {
            body.put("valueMap", request.valueMap);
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
            new TeaPair("action", "SendIsvCardMessage"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/cardMessages/send"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SendIsvCardMessageResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>ISV发送卡片消息</p>
     * 
     * @param request SendIsvCardMessageRequest
     * @return SendIsvCardMessageResponse
     */
    public SendIsvCardMessageResponse sendIsvCardMessage(SendIsvCardMessageRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SendIsvCardMessageHeaders headers = new SendIsvCardMessageHeaders();
        return this.sendIsvCardMessageWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>发送实人认证邀请消息</p>
     * 
     * @param request SendRealAuthInviteMessageRequest
     * @param headers SendRealAuthInviteMessageHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SendRealAuthInviteMessageResponse
     */
    public SendRealAuthInviteMessageResponse sendRealAuthInviteMessageWithOptions(SendRealAuthInviteMessageRequest request, SendRealAuthInviteMessageHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.inviterId)) {
            body.put("inviterId", request.inviterId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.onWorkingEmpSearchVO)) {
            body.put("onWorkingEmpSearchVO", request.onWorkingEmpSearchVO);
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
            new TeaPair("action", "SendRealAuthInviteMessage"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/realAuth/send"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SendRealAuthInviteMessageResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>发送实人认证邀请消息</p>
     * 
     * @param request SendRealAuthInviteMessageRequest
     * @return SendRealAuthInviteMessageResponse
     */
    public SendRealAuthInviteMessageResponse sendRealAuthInviteMessage(SendRealAuthInviteMessageRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SendRealAuthInviteMessageHeaders headers = new SendRealAuthInviteMessageHeaders();
        return this.sendRealAuthInviteMessageWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>初始化解决方案任务</p>
     * 
     * @param request SolutionTaskInitRequest
     * @param headers SolutionTaskInitHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SolutionTaskInitResponse
     */
    public SolutionTaskInitResponse solutionTaskInitWithOptions(SolutionTaskInitRequest request, SolutionTaskInitHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.solutionType)) {
            query.put("solutionType", request.solutionType);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.category)) {
            body.put("category", request.category);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.claimTime)) {
            body.put("claimTime", request.claimTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.description)) {
            body.put("description", request.description);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.finishTime)) {
            body.put("finishTime", request.finishTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.outerId)) {
            body.put("outerId", request.outerId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.status)) {
            body.put("status", request.status);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.title)) {
            body.put("title", request.title);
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
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query)),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "SolutionTaskInit"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/solutions/tasks/init"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SolutionTaskInitResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>初始化解决方案任务</p>
     * 
     * @param request SolutionTaskInitRequest
     * @return SolutionTaskInitResponse
     */
    public SolutionTaskInitResponse solutionTaskInit(SolutionTaskInitRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SolutionTaskInitHeaders headers = new SolutionTaskInitHeaders();
        return this.solutionTaskInitWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>保存解决方案任务</p>
     * 
     * @param request SolutionTaskSaveRequest
     * @param headers SolutionTaskSaveHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SolutionTaskSaveResponse
     */
    public SolutionTaskSaveResponse solutionTaskSaveWithOptions(SolutionTaskSaveRequest request, SolutionTaskSaveHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.solutionType)) {
            query.put("solutionType", request.solutionType);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.claimTime)) {
            body.put("claimTime", request.claimTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.description)) {
            body.put("description", request.description);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.finishTime)) {
            body.put("finishTime", request.finishTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.outerId)) {
            body.put("outerId", request.outerId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.solutionInstanceId)) {
            body.put("solutionInstanceId", request.solutionInstanceId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.startTime)) {
            body.put("startTime", request.startTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.status)) {
            body.put("status", request.status);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.taskType)) {
            body.put("taskType", request.taskType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.templateOuterId)) {
            body.put("templateOuterId", request.templateOuterId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.title)) {
            body.put("title", request.title);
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
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query)),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "SolutionTaskSave"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/solutions/tasks/save"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SolutionTaskSaveResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>保存解决方案任务</p>
     * 
     * @param request SolutionTaskSaveRequest
     * @return SolutionTaskSaveResponse
     */
    public SolutionTaskSaveResponse solutionTaskSave(SolutionTaskSaveRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SolutionTaskSaveHeaders headers = new SolutionTaskSaveHeaders();
        return this.solutionTaskSaveWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>同步解决方案状态</p>
     * 
     * @param request SyncSolutionStatusRequest
     * @param headers SyncSolutionStatusHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SyncSolutionStatusResponse
     */
    public SyncSolutionStatusResponse syncSolutionStatusWithOptions(SyncSolutionStatusRequest request, SyncSolutionStatusHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizId)) {
            body.put("bizId", request.bizId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.solutionStatus)) {
            body.put("solutionStatus", request.solutionStatus);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.solutionType)) {
            body.put("solutionType", request.solutionType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.tenantId)) {
            body.put("tenantId", request.tenantId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.userIds)) {
            body.put("userIds", request.userIds);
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
            new TeaPair("action", "SyncSolutionStatus"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/solutions/statuses/sync"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SyncSolutionStatusResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>同步解决方案状态</p>
     * 
     * @param request SyncSolutionStatusRequest
     * @return SyncSolutionStatusResponse
     */
    public SyncSolutionStatusResponse syncSolutionStatus(SyncSolutionStatusRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SyncSolutionStatusHeaders headers = new SyncSolutionStatusHeaders();
        return this.syncSolutionStatusWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>同步解决方案任务模版</p>
     * 
     * @param request SyncTaskTemplateRequest
     * @param headers SyncTaskTemplateHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SyncTaskTemplateResponse
     */
    public SyncTaskTemplateResponse syncTaskTemplateWithOptions(SyncTaskTemplateRequest request, SyncTaskTemplateHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.solutionType)) {
            query.put("solutionType", request.solutionType);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.delete)) {
            body.put("delete", request.delete);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.des)) {
            body.put("des", request.des);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.ext)) {
            body.put("ext", request.ext);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.name)) {
            body.put("name", request.name);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.optUserId)) {
            body.put("optUserId", request.optUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.outerId)) {
            body.put("outerId", request.outerId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.taskScopeVO)) {
            body.put("taskScopeVO", request.taskScopeVO);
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
            new TeaPair("query", com.aliyun.openapiutil.Client.query(query)),
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "SyncTaskTemplate"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/solutions/tasks/templates/sync"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SyncTaskTemplateResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>同步解决方案任务模版</p>
     * 
     * @param request SyncTaskTemplateRequest
     * @return SyncTaskTemplateResponse
     */
    public SyncTaskTemplateResponse syncTaskTemplate(SyncTaskTemplateRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SyncTaskTemplateHeaders headers = new SyncTaskTemplateHeaders();
        return this.syncTaskTemplateWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>更新花名册自定义字段</p>
     * 
     * @param request UpdateCustomRosterFieldRequest
     * @param headers UpdateCustomRosterFieldHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdateCustomRosterFieldResponse
     */
    public UpdateCustomRosterFieldResponse updateCustomRosterFieldWithOptions(UpdateCustomRosterFieldRequest request, UpdateCustomRosterFieldHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.contactClientFlag)) {
            body.put("contactClientFlag", request.contactClientFlag);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contactFlag)) {
            body.put("contactFlag", request.contactFlag);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contactSource)) {
            body.put("contactSource", request.contactSource);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contactSystemFlag)) {
            body.put("contactSystemFlag", request.contactSystemFlag);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.deleted)) {
            body.put("deleted", request.deleted);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.derived)) {
            body.put("derived", request.derived);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.disabled)) {
            body.put("disabled", request.disabled);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.editFromEmployeeFlag)) {
            body.put("editFromEmployeeFlag", request.editFromEmployeeFlag);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.editableByHr)) {
            body.put("editableByHr", request.editableByHr);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fieldCode)) {
            body.put("fieldCode", request.fieldCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fieldName)) {
            body.put("fieldName", request.fieldName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fieldTip)) {
            body.put("fieldTip", request.fieldTip);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fieldType)) {
            body.put("fieldType", request.fieldType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.groupId)) {
            body.put("groupId", request.groupId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.hiddenFromEmployeeFlag)) {
            body.put("hiddenFromEmployeeFlag", request.hiddenFromEmployeeFlag);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.hint)) {
            body.put("hint", request.hint);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.historyField)) {
            body.put("historyField", request.historyField);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.index)) {
            body.put("index", request.index);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.modifyOptions)) {
            body.put("modifyOptions", request.modifyOptions);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.noWatermark)) {
            body.put("noWatermark", request.noWatermark);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.numberDecimalPlace)) {
            body.put("numberDecimalPlace", request.numberDecimalPlace);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.numberFormatType)) {
            body.put("numberFormatType", request.numberFormatType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.numberValueType)) {
            body.put("numberValueType", request.numberValueType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.optionText)) {
            body.put("optionText", request.optionText);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.required)) {
            body.put("required", request.required);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sourceFieldCode)) {
            body.put("sourceFieldCode", request.sourceFieldCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.systemFlag)) {
            body.put("systemFlag", request.systemFlag);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.textToSelectField)) {
            body.put("textToSelectField", request.textToSelectField);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.updateUserId)) {
            body.put("updateUserId", request.updateUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.value)) {
            body.put("value", request.value);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.visibleByEmp)) {
            body.put("visibleByEmp", request.visibleByEmp);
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
            new TeaPair("action", "UpdateCustomRosterField"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/customRosterField/update"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdateCustomRosterFieldResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>更新花名册自定义字段</p>
     * 
     * @param request UpdateCustomRosterFieldRequest
     * @return UpdateCustomRosterFieldResponse
     */
    public UpdateCustomRosterFieldResponse updateCustomRosterField(UpdateCustomRosterFieldRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdateCustomRosterFieldHeaders headers = new UpdateCustomRosterFieldHeaders();
        return this.updateCustomRosterFieldWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>更新待离职信息</p>
     * 
     * @param request UpdateEmpDismissionInfoRequest
     * @param headers UpdateEmpDismissionInfoHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdateEmpDismissionInfoResponse
     */
    public UpdateEmpDismissionInfoResponse updateEmpDismissionInfoWithOptions(UpdateEmpDismissionInfoRequest request, UpdateEmpDismissionInfoHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.dismissionMemo)) {
            body.put("dismissionMemo", request.dismissionMemo);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.lastWorkDate)) {
            body.put("lastWorkDate", request.lastWorkDate);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.partner)) {
            body.put("partner", request.partner);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.terminationReasonPassive)) {
            body.put("terminationReasonPassive", request.terminationReasonPassive);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.terminationReasonVoluntary)) {
            body.put("terminationReasonVoluntary", request.terminationReasonVoluntary);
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
            new TeaPair("action", "UpdateEmpDismissionInfo"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/pendingDismission/infos"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdateEmpDismissionInfoResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>更新待离职信息</p>
     * 
     * @param request UpdateEmpDismissionInfoRequest
     * @return UpdateEmpDismissionInfoResponse
     */
    public UpdateEmpDismissionInfoResponse updateEmpDismissionInfo(UpdateEmpDismissionInfoRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdateEmpDismissionInfoHeaders headers = new UpdateEmpDismissionInfoHeaders();
        return this.updateEmpDismissionInfoWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>更新法人公司名称</p>
     * 
     * @param request UpdateHrmLegalEntityNameRequest
     * @param headers UpdateHrmLegalEntityNameHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdateHrmLegalEntityNameResponse
     */
    public UpdateHrmLegalEntityNameResponse updateHrmLegalEntityNameWithOptions(UpdateHrmLegalEntityNameRequest request, UpdateHrmLegalEntityNameHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.dingTenantId)) {
            query.put("dingTenantId", request.dingTenantId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.legalEntityName)) {
            query.put("legalEntityName", request.legalEntityName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.originLegalEntityName)) {
            query.put("originLegalEntityName", request.originLegalEntityName);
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
            new TeaPair("action", "UpdateHrmLegalEntityName"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/masters/legalEntities/companyNames"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdateHrmLegalEntityNameResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>更新法人公司名称</p>
     * 
     * @param request UpdateHrmLegalEntityNameRequest
     * @return UpdateHrmLegalEntityNameResponse
     */
    public UpdateHrmLegalEntityNameResponse updateHrmLegalEntityName(UpdateHrmLegalEntityNameRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdateHrmLegalEntityNameHeaders headers = new UpdateHrmLegalEntityNameHeaders();
        return this.updateHrmLegalEntityNameWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>更新法人公司</p>
     * 
     * @param request UpdateHrmLegalEntityWithoutNameRequest
     * @param headers UpdateHrmLegalEntityWithoutNameHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdateHrmLegalEntityWithoutNameResponse
     */
    public UpdateHrmLegalEntityWithoutNameResponse updateHrmLegalEntityWithoutNameWithOptions(UpdateHrmLegalEntityWithoutNameRequest request, UpdateHrmLegalEntityWithoutNameHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.dingTenantId)) {
            query.put("dingTenantId", request.dingTenantId);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.corpId)) {
            body.put("corpId", request.corpId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.createUserId)) {
            body.put("createUserId", request.createUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.ext)) {
            body.put("ext", request.ext);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.legalEntityName)) {
            body.put("legalEntityName", request.legalEntityName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.legalEntityShortName)) {
            body.put("legalEntityShortName", request.legalEntityShortName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.legalEntityStatus)) {
            body.put("legalEntityStatus", request.legalEntityStatus);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.legalPersonName)) {
            body.put("legalPersonName", request.legalPersonName);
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
            new TeaPair("action", "UpdateHrmLegalEntityWithoutName"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/masters/legalEntities/companies"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdateHrmLegalEntityWithoutNameResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>更新法人公司</p>
     * 
     * @param request UpdateHrmLegalEntityWithoutNameRequest
     * @return UpdateHrmLegalEntityWithoutNameResponse
     */
    public UpdateHrmLegalEntityWithoutNameResponse updateHrmLegalEntityWithoutName(UpdateHrmLegalEntityWithoutNameRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdateHrmLegalEntityWithoutNameHeaders headers = new UpdateHrmLegalEntityWithoutNameHeaders();
        return this.updateHrmLegalEntityWithoutNameWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事更新版本回退按钮状态</p>
     * 
     * @param request UpdateHrmVersionRollBackStatusRequest
     * @param headers UpdateHrmVersionRollBackStatusHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdateHrmVersionRollBackStatusResponse
     */
    public UpdateHrmVersionRollBackStatusResponse updateHrmVersionRollBackStatusWithOptions(UpdateHrmVersionRollBackStatusRequest request, UpdateHrmVersionRollBackStatusHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.configValue)) {
            body.put("configValue", request.configValue);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.optUserId)) {
            body.put("optUserId", request.optUserId);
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
            new TeaPair("action", "UpdateHrmVersionRollBackStatus"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/versions/rollbackButtons/statuses"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdateHrmVersionRollBackStatusResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>智能人事更新版本回退按钮状态</p>
     * 
     * @param request UpdateHrmVersionRollBackStatusRequest
     * @return UpdateHrmVersionRollBackStatusResponse
     */
    public UpdateHrmVersionRollBackStatusResponse updateHrmVersionRollBackStatus(UpdateHrmVersionRollBackStatusRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdateHrmVersionRollBackStatusHeaders headers = new UpdateHrmVersionRollBackStatusHeaders();
        return this.updateHrmVersionRollBackStatusWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>ISV更新卡片消息</p>
     * 
     * @param request UpdateIsvCardMessageRequest
     * @param headers UpdateIsvCardMessageHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdateIsvCardMessageResponse
     */
    public UpdateIsvCardMessageResponse updateIsvCardMessageWithOptions(UpdateIsvCardMessageRequest request, UpdateIsvCardMessageHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.agentId)) {
            query.put("agentId", request.agentId);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizId)) {
            body.put("bizId", request.bizId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.messageType)) {
            body.put("messageType", request.messageType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sceneType)) {
            body.put("sceneType", request.sceneType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.scope)) {
            body.put("scope", request.scope);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.valueMap)) {
            body.put("valueMap", request.valueMap);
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
            new TeaPair("action", "UpdateIsvCardMessage"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/cardMessages"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdateIsvCardMessageResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>ISV更新卡片消息</p>
     * 
     * @param request UpdateIsvCardMessageRequest
     * @return UpdateIsvCardMessageResponse
     */
    public UpdateIsvCardMessageResponse updateIsvCardMessage(UpdateIsvCardMessageRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdateIsvCardMessageHeaders headers = new UpdateIsvCardMessageHeaders();
        return this.updateIsvCardMessageWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>更新花名册字段分组</p>
     * 
     * @param request UpdateRosterFieldFormRequest
     * @param headers UpdateRosterFieldFormHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdateRosterFieldFormResponse
     */
    public UpdateRosterFieldFormResponse updateRosterFieldFormWithOptions(UpdateRosterFieldFormRequest request, UpdateRosterFieldFormHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.detail)) {
            body.put("detail", request.detail);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.formId)) {
            body.put("formId", request.formId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.name)) {
            body.put("name", request.name);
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
            new TeaPair("action", "UpdateRosterFieldForm"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/rosterFieldForm/update"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdateRosterFieldFormResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>更新花名册字段分组</p>
     * 
     * @param request UpdateRosterFieldFormRequest
     * @return UpdateRosterFieldFormResponse
     */
    public UpdateRosterFieldFormResponse updateRosterFieldForm(UpdateRosterFieldFormRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdateRosterFieldFormHeaders headers = new UpdateRosterFieldFormHeaders();
        return this.updateRosterFieldFormWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>上传附件材料</p>
     * 
     * @param request UploadAttachmentRequest
     * @param headers UploadAttachmentHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UploadAttachmentResponse
     */
    public UploadAttachmentResponse uploadAttachmentWithOptions(UploadAttachmentRequest request, UploadAttachmentHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.mediaId)) {
            body.put("mediaId", request.mediaId);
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
            new TeaPair("action", "UploadAttachment"),
            new TeaPair("version", "hrm_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/hrm/attachments/upload"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UploadAttachmentResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>上传附件材料</p>
     * 
     * @param request UploadAttachmentRequest
     * @return UploadAttachmentResponse
     */
    public UploadAttachmentResponse uploadAttachment(UploadAttachmentRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UploadAttachmentHeaders headers = new UploadAttachmentHeaders();
        return this.uploadAttachmentWithOptions(request, headers, runtime);
    }
}
