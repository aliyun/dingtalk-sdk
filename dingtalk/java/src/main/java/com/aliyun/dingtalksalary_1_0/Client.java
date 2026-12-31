// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalksalary_1_0;

import com.aliyun.tea.*;
import com.aliyun.dingtalksalary_1_0.models.*;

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
     * <p>小微薪酬获取薪资记录</p>
     * 
     * @param request GetSalaryCalculationRequest
     * @param headers GetSalaryCalculationHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetSalaryCalculationResponse
     */
    public GetSalaryCalculationResponse getSalaryCalculationWithOptions(GetSalaryCalculationRequest request, GetSalaryCalculationHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.date)) {
            query.put("date", request.date);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.salaryGroupId)) {
            query.put("salaryGroupId", request.salaryGroupId);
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
            new TeaPair("action", "GetSalaryCalculation"),
            new TeaPair("version", "salary_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/salary/calculation"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetSalaryCalculationResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>小微薪酬获取薪资记录</p>
     * 
     * @param request GetSalaryCalculationRequest
     * @return GetSalaryCalculationResponse
     */
    public GetSalaryCalculationResponse getSalaryCalculation(GetSalaryCalculationRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetSalaryCalculationHeaders headers = new GetSalaryCalculationHeaders();
        return this.getSalaryCalculationWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>小微薪酬获取薪资组</p>
     * 
     * @param request GetSalaryGroupRequest
     * @param headers GetSalaryGroupHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetSalaryGroupResponse
     */
    public GetSalaryGroupResponse getSalaryGroupWithOptions(GetSalaryGroupRequest request, GetSalaryGroupHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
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
            new TeaPair("action", "GetSalaryGroup"),
            new TeaPair("version", "salary_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/salary/group"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetSalaryGroupResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>小微薪酬获取薪资组</p>
     * 
     * @param request GetSalaryGroupRequest
     * @return GetSalaryGroupResponse
     */
    public GetSalaryGroupResponse getSalaryGroup(GetSalaryGroupRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetSalaryGroupHeaders headers = new GetSalaryGroupHeaders();
        return this.getSalaryGroupWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>小微薪酬获取薪资项目</p>
     * 
     * @param request GetSalaryItemRequest
     * @param headers GetSalaryItemHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetSalaryItemResponse
     */
    public GetSalaryItemResponse getSalaryItemWithOptions(GetSalaryItemRequest request, GetSalaryItemHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.salaryItemGroupId)) {
            query.put("salaryItemGroupId", request.salaryItemGroupId);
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
            new TeaPair("action", "GetSalaryItem"),
            new TeaPair("version", "salary_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/salary/item"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetSalaryItemResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>小微薪酬获取薪资项目</p>
     * 
     * @param request GetSalaryItemRequest
     * @return GetSalaryItemResponse
     */
    public GetSalaryItemResponse getSalaryItem(GetSalaryItemRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetSalaryItemHeaders headers = new GetSalaryItemHeaders();
        return this.getSalaryItemWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>小微薪酬获取薪资项目大类</p>
     * 
     * @param request GetSalaryItemGroupRequest
     * @param headers GetSalaryItemGroupHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetSalaryItemGroupResponse
     */
    public GetSalaryItemGroupResponse getSalaryItemGroupWithOptions(GetSalaryItemGroupRequest request, GetSalaryItemGroupHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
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
            new TeaPair("action", "GetSalaryItemGroup"),
            new TeaPair("version", "salary_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/salary/itemGroup"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetSalaryItemGroupResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>小微薪酬获取薪资项目大类</p>
     * 
     * @param request GetSalaryItemGroupRequest
     * @return GetSalaryItemGroupResponse
     */
    public GetSalaryItemGroupResponse getSalaryItemGroup(GetSalaryItemGroupRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetSalaryItemGroupHeaders headers = new GetSalaryItemGroupHeaders();
        return this.getSalaryItemGroupWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>小微薪酬获取薪资记录数据</p>
     * 
     * @param request ListSalaryCalculationRequest
     * @param headers ListSalaryCalculationHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ListSalaryCalculationResponse
     */
    public ListSalaryCalculationResponse listSalaryCalculationWithOptions(ListSalaryCalculationRequest request, ListSalaryCalculationHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.date)) {
            body.put("date", request.date);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.pageIndex)) {
            body.put("pageIndex", request.pageIndex);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.pageSize)) {
            body.put("pageSize", request.pageSize);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.salaryGroupId)) {
            body.put("salaryGroupId", request.salaryGroupId);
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
            new TeaPair("action", "ListSalaryCalculation"),
            new TeaPair("version", "salary_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/salary/calculation"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ListSalaryCalculationResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>小微薪酬获取薪资记录数据</p>
     * 
     * @param request ListSalaryCalculationRequest
     * @return ListSalaryCalculationResponse
     */
    public ListSalaryCalculationResponse listSalaryCalculation(ListSalaryCalculationRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ListSalaryCalculationHeaders headers = new ListSalaryCalculationHeaders();
        return this.listSalaryCalculationWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>小微薪酬撤销定调薪数据</p>
     * 
     * @param request RevokeSalaryArchivesRequest
     * @param headers RevokeSalaryArchivesHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return RevokeSalaryArchivesResponse
     */
    public RevokeSalaryArchivesResponse revokeSalaryArchivesWithOptions(RevokeSalaryArchivesRequest request, RevokeSalaryArchivesHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.effectiveDate)) {
            body.put("effectiveDate", request.effectiveDate);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.opUserId)) {
            body.put("opUserId", request.opUserId);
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
            new TeaPair("action", "RevokeSalaryArchives"),
            new TeaPair("version", "salary_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/salary/archives"),
            new TeaPair("method", "DELETE"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new RevokeSalaryArchivesResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>小微薪酬撤销定调薪数据</p>
     * 
     * @param request RevokeSalaryArchivesRequest
     * @return RevokeSalaryArchivesResponse
     */
    public RevokeSalaryArchivesResponse revokeSalaryArchives(RevokeSalaryArchivesRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        RevokeSalaryArchivesHeaders headers = new RevokeSalaryArchivesHeaders();
        return this.revokeSalaryArchivesWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>小微薪酬保存定调薪数据</p>
     * 
     * @param request SaveSalaryArchivesRequest
     * @param headers SaveSalaryArchivesHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SaveSalaryArchivesResponse
     */
    public SaveSalaryArchivesResponse saveSalaryArchivesWithOptions(SaveSalaryArchivesRequest request, SaveSalaryArchivesHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.adjustMemo)) {
            body.put("adjustMemo", request.adjustMemo);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.contents)) {
            body.put("contents", request.contents);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.effectiveDate)) {
            body.put("effectiveDate", request.effectiveDate);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.opUserId)) {
            body.put("opUserId", request.opUserId);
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
            new TeaPair("action", "SaveSalaryArchives"),
            new TeaPair("version", "salary_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/salary/archives"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SaveSalaryArchivesResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>小微薪酬保存定调薪数据</p>
     * 
     * @param request SaveSalaryArchivesRequest
     * @return SaveSalaryArchivesResponse
     */
    public SaveSalaryArchivesResponse saveSalaryArchives(SaveSalaryArchivesRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SaveSalaryArchivesHeaders headers = new SaveSalaryArchivesHeaders();
        return this.saveSalaryArchivesWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>小微薪酬获取薪资记录写入</p>
     * 
     * @param request WriteSalaryCalculationRequest
     * @param headers WriteSalaryCalculationHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return WriteSalaryCalculationResponse
     */
    public WriteSalaryCalculationResponse writeSalaryCalculationWithOptions(WriteSalaryCalculationRequest request, WriteSalaryCalculationHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.date)) {
            body.put("date", request.date);
        }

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
            new TeaPair("action", "WriteSalaryCalculation"),
            new TeaPair("version", "salary_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/salary/calculation/write"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new WriteSalaryCalculationResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>小微薪酬获取薪资记录写入</p>
     * 
     * @param request WriteSalaryCalculationRequest
     * @return WriteSalaryCalculationResponse
     */
    public WriteSalaryCalculationResponse writeSalaryCalculation(WriteSalaryCalculationRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        WriteSalaryCalculationHeaders headers = new WriteSalaryCalculationHeaders();
        return this.writeSalaryCalculationWithOptions(request, headers, runtime);
    }
}
