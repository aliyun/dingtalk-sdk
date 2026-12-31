// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkaiot_1_0;

import com.aliyun.tea.*;
import com.aliyun.dingtalkaiot_1_0.models.*;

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
     * <p>检查指定设备的固件升级</p>
     * 
     * @param request CheckDeviceUpdateRequest
     * @param headers CheckDeviceUpdateHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CheckDeviceUpdateResponse
     */
    public CheckDeviceUpdateResponse checkDeviceUpdateWithOptions(String productKey, String deviceName, CheckDeviceUpdateRequest request, CheckDeviceUpdateHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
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
            new TeaPair("body", com.aliyun.teautil.Common.toArray(request.body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "CheckDeviceUpdate"),
            new TeaPair("version", "aiot_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/aiot/products/" + productKey + "/devices/" + deviceName + "/firmware/checkUpdate"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CheckDeviceUpdateResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>检查指定设备的固件升级</p>
     * 
     * @param request CheckDeviceUpdateRequest
     * @return CheckDeviceUpdateResponse
     */
    public CheckDeviceUpdateResponse checkDeviceUpdate(String productKey, String deviceName, CheckDeviceUpdateRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CheckDeviceUpdateHeaders headers = new CheckDeviceUpdateHeaders();
        return this.checkDeviceUpdateWithOptions(productKey, deviceName, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>确认执行设备固件升级</p>
     * 
     * @param request ConfirmFirmwareUpgradeRequest
     * @param headers ConfirmFirmwareUpgradeHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ConfirmFirmwareUpgradeResponse
     */
    public ConfirmFirmwareUpgradeResponse confirmFirmwareUpgradeWithOptions(String productKey, String deviceName, ConfirmFirmwareUpgradeRequest request, ConfirmFirmwareUpgradeHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.moduleName)) {
            query.put("moduleName", request.moduleName);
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
            new TeaPair("action", "ConfirmFirmwareUpgrade"),
            new TeaPair("version", "aiot_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/aiot/products/" + productKey + "/devices/" + deviceName + "/firmware/confirmUpgrade"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ConfirmFirmwareUpgradeResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>确认执行设备固件升级</p>
     * 
     * @param request ConfirmFirmwareUpgradeRequest
     * @return ConfirmFirmwareUpgradeResponse
     */
    public ConfirmFirmwareUpgradeResponse confirmFirmwareUpgrade(String productKey, String deviceName, ConfirmFirmwareUpgradeRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ConfirmFirmwareUpgradeHeaders headers = new ConfirmFirmwareUpgradeHeaders();
        return this.confirmFirmwareUpgradeWithOptions(productKey, deviceName, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询指定设备的详情</p>
     * 
     * @param request GetDeviceDetailRequest
     * @param headers GetDeviceDetailHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetDeviceDetailResponse
     */
    public GetDeviceDetailResponse getDeviceDetailWithOptions(GetDeviceDetailRequest request, GetDeviceDetailHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.deviceName)) {
            query.put("deviceName", request.deviceName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.productKey)) {
            query.put("productKey", request.productKey);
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
            new TeaPair("action", "GetDeviceDetail"),
            new TeaPair("version", "aiot_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/aiot/products/deviceDetail"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetDeviceDetailResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询指定设备的详情</p>
     * 
     * @param request GetDeviceDetailRequest
     * @return GetDeviceDetailResponse
     */
    public GetDeviceDetailResponse getDeviceDetail(GetDeviceDetailRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetDeviceDetailHeaders headers = new GetDeviceDetailHeaders();
        return this.getDeviceDetailWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>读取指定设备的属性快照</p>
     * 
     * @param request GetDevicePropertiesRequest
     * @param headers GetDevicePropertiesHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetDevicePropertiesResponse
     */
    public GetDevicePropertiesResponse getDevicePropertiesWithOptions(String productKey, String deviceName, GetDevicePropertiesRequest request, GetDevicePropertiesHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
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
            new TeaPair("action", "GetDeviceProperties"),
            new TeaPair("version", "aiot_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/aiot/products/" + productKey + "/devices/" + deviceName + "/properties/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetDevicePropertiesResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>读取指定设备的属性快照</p>
     * 
     * @param request GetDevicePropertiesRequest
     * @return GetDevicePropertiesResponse
     */
    public GetDevicePropertiesResponse getDeviceProperties(String productKey, String deviceName, GetDevicePropertiesRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetDevicePropertiesHeaders headers = new GetDevicePropertiesHeaders();
        return this.getDevicePropertiesWithOptions(productKey, deviceName, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询设备服务调用结果</p>
     * 
     * @param request GetServiceInvocationRequest
     * @param headers GetServiceInvocationHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetServiceInvocationResponse
     */
    public GetServiceInvocationResponse getServiceInvocationWithOptions(GetServiceInvocationRequest request, GetServiceInvocationHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.invocationId)) {
            query.put("invocationId", request.invocationId);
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
            new TeaPair("action", "GetServiceInvocation"),
            new TeaPair("version", "aiot_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/aiot/serviceInvocations"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetServiceInvocationResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询设备服务调用结果</p>
     * 
     * @param request GetServiceInvocationRequest
     * @return GetServiceInvocationResponse
     */
    public GetServiceInvocationResponse getServiceInvocation(GetServiceInvocationRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetServiceInvocationHeaders headers = new GetServiceInvocationHeaders();
        return this.getServiceInvocationWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>调用指定设备的物模型服务</p>
     * 
     * @param request InvokeDeviceServiceRequest
     * @param headers InvokeDeviceServiceHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return InvokeDeviceServiceResponse
     */
    public InvokeDeviceServiceResponse invokeDeviceServiceWithOptions(String productKey, String deviceName, String serviceIdentifier, InvokeDeviceServiceRequest request, InvokeDeviceServiceHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.args)) {
            body.put("args", request.args);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.timeoutSeconds)) {
            body.put("timeoutSeconds", request.timeoutSeconds);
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
            new TeaPair("action", "InvokeDeviceService"),
            new TeaPair("version", "aiot_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/aiot/products/" + productKey + "/devices/" + deviceName + "/services/" + serviceIdentifier + "/invoke"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new InvokeDeviceServiceResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>调用指定设备的物模型服务</p>
     * 
     * @param request InvokeDeviceServiceRequest
     * @return InvokeDeviceServiceResponse
     */
    public InvokeDeviceServiceResponse invokeDeviceService(String productKey, String deviceName, String serviceIdentifier, InvokeDeviceServiceRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        InvokeDeviceServiceHeaders headers = new InvokeDeviceServiceHeaders();
        return this.invokeDeviceServiceWithOptions(productKey, deviceName, serviceIdentifier, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>设置指定设备的属性</p>
     * 
     * @param request SetDevicePropertiesRequest
     * @param headers SetDevicePropertiesHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SetDevicePropertiesResponse
     */
    public SetDevicePropertiesResponse setDevicePropertiesWithOptions(String productKey, String deviceName, SetDevicePropertiesRequest request, SetDevicePropertiesHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.body)) {
            body.put("body", request.body);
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
            new TeaPair("action", "SetDeviceProperties"),
            new TeaPair("version", "aiot_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/aiot/products/" + productKey + "/devices/" + deviceName + "/properties"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SetDevicePropertiesResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>设置指定设备的属性</p>
     * 
     * @param request SetDevicePropertiesRequest
     * @return SetDevicePropertiesResponse
     */
    public SetDevicePropertiesResponse setDeviceProperties(String productKey, String deviceName, SetDevicePropertiesRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SetDevicePropertiesHeaders headers = new SetDevicePropertiesHeaders();
        return this.setDevicePropertiesWithOptions(productKey, deviceName, request, headers, runtime);
    }
}
