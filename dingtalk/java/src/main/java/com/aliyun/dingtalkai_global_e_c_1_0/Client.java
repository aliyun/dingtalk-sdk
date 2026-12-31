// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkai_global_e_c_1_0;

import com.aliyun.tea.*;
import com.aliyun.dingtalkai_global_e_c_1_0.models.*;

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
     * <p>业务code回调</p>
     * 
     * @param request BusinessCodeCallbackRequest
     * @param headers BusinessCodeCallbackHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return BusinessCodeCallbackResponse
     */
    public BusinessCodeCallbackResponse businessCodeCallbackWithOptions(BusinessCodeCallbackRequest request, BusinessCodeCallbackHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.businessCode)) {
            body.put("businessCode", request.businessCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.eventType)) {
            body.put("eventType", request.eventType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.status)) {
            body.put("status", request.status);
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
            new TeaPair("action", "BusinessCodeCallback"),
            new TeaPair("version", "aiGlobalEC_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/aiGlobalEC/businessCode/callback"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new BusinessCodeCallbackResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>业务code回调</p>
     * 
     * @param request BusinessCodeCallbackRequest
     * @return BusinessCodeCallbackResponse
     */
    public BusinessCodeCallbackResponse businessCodeCallback(BusinessCodeCallbackRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        BusinessCodeCallbackHeaders headers = new BusinessCodeCallbackHeaders();
        return this.businessCodeCallbackWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>全渠道运营客服tiktok消息接入</p>
     * 
     * @param request ConnectionOmniChannelTiktokMessageRequest
     * @param headers ConnectionOmniChannelTiktokMessageHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ConnectionOmniChannelTiktokMessageResponse
     */
    public ConnectionOmniChannelTiktokMessageResponse connectionOmniChannelTiktokMessageWithOptions(ConnectionOmniChannelTiktokMessageRequest request, ConnectionOmniChannelTiktokMessageHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.tiktokContentJsonString)) {
            body.put("tiktokContentJsonString", request.tiktokContentJsonString);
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
            new TeaPair("action", "ConnectionOmniChannelTiktokMessage"),
            new TeaPair("version", "aiGlobalEC_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/aiGlobalEC/omniChannel/tiktok/im/message/process"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ConnectionOmniChannelTiktokMessageResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>全渠道运营客服tiktok消息接入</p>
     * 
     * @param request ConnectionOmniChannelTiktokMessageRequest
     * @return ConnectionOmniChannelTiktokMessageResponse
     */
    public ConnectionOmniChannelTiktokMessageResponse connectionOmniChannelTiktokMessage(ConnectionOmniChannelTiktokMessageRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ConnectionOmniChannelTiktokMessageHeaders headers = new ConnectionOmniChannelTiktokMessageHeaders();
        return this.connectionOmniChannelTiktokMessageWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取当前登录用户版本信息</p>
     * 
     * @param request GetLoginUserRequest
     * @param headers GetLoginUserHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetLoginUserResponse
     */
    public GetLoginUserResponse getLoginUserWithOptions(GetLoginUserRequest request, GetLoginUserHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.authCode)) {
            body.put("authCode", request.authCode);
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
            new TeaPair("action", "GetLoginUser"),
            new TeaPair("version", "aiGlobalEC_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/aiGlobalEC/authCode/getLoginUser"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetLoginUserResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取当前登录用户版本信息</p>
     * 
     * @param request GetLoginUserRequest
     * @return GetLoginUserResponse
     */
    public GetLoginUserResponse getLoginUser(GetLoginUserRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetLoginUserHeaders headers = new GetLoginUserHeaders();
        return this.getLoginUserWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>提供给HHO的异步回调接口</p>
     * 
     * @param request HhoCallBackRequest
     * @param headers HhoCallBackHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return HhoCallBackResponse
     */
    public HhoCallBackResponse hhoCallBackWithOptions(HhoCallBackRequest request, HhoCallBackHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.data)) {
            body.put("data", request.data);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.dtNotificationId)) {
            body.put("dtNotificationId", request.dtNotificationId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.shopId)) {
            body.put("shopId", request.shopId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.timestamp)) {
            body.put("timestamp", request.timestamp);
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
            new TeaPair("action", "HhoCallBack"),
            new TeaPair("version", "aiGlobalEC_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/aiGlobalEC/hho/callback"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new HhoCallBackResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>提供给HHO的异步回调接口</p>
     * 
     * @param request HhoCallBackRequest
     * @return HhoCallBackResponse
     */
    public HhoCallBackResponse hhoCallBack(HhoCallBackRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        HhoCallBackHeaders headers = new HhoCallBackHeaders();
        return this.hhoCallBackWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>刊登的对外开放Api</p>
     * 
     * @param request LaunchRequest
     * @param headers LaunchHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return LaunchResponse
     */
    public LaunchResponse launchWithOptions(LaunchRequest request, LaunchHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.description)) {
            body.put("description", request.description);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.imageUrls)) {
            body.put("imageUrls", request.imageUrls);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.platform)) {
            body.put("platform", request.platform);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.productName)) {
            body.put("productName", request.productName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sellingPoints)) {
            body.put("sellingPoints", request.sellingPoints);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sourceData)) {
            body.put("sourceData", request.sourceData);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.variants)) {
            body.put("variants", request.variants);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.videoUrls)) {
            body.put("videoUrls", request.videoUrls);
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
            new TeaPair("action", "Launch"),
            new TeaPair("version", "aiGlobalEC_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/aiGlobalEC/launch"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new LaunchResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>刊登的对外开放Api</p>
     * 
     * @param request LaunchRequest
     * @return LaunchResponse
     */
    public LaunchResponse launch(LaunchRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        LaunchHeaders headers = new LaunchHeaders();
        return this.launchWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>根据businessCode查询商品图片信息</p>
     * 
     * @param request QueryBusinessCodeInfoRequest
     * @param headers QueryBusinessCodeInfoHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryBusinessCodeInfoResponse
     */
    public QueryBusinessCodeInfoResponse queryBusinessCodeInfoWithOptions(QueryBusinessCodeInfoRequest request, QueryBusinessCodeInfoHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.businessCode)) {
            body.put("businessCode", request.businessCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.eventType)) {
            body.put("eventType", request.eventType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.status)) {
            body.put("status", request.status);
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
            new TeaPair("action", "QueryBusinessCodeInfo"),
            new TeaPair("version", "aiGlobalEC_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/aiGlobalEC/businessCode/queryInfo"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryBusinessCodeInfoResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>根据businessCode查询商品图片信息</p>
     * 
     * @param request QueryBusinessCodeInfoRequest
     * @return QueryBusinessCodeInfoResponse
     */
    public QueryBusinessCodeInfoResponse queryBusinessCodeInfo(QueryBusinessCodeInfoRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryBusinessCodeInfoHeaders headers = new QueryBusinessCodeInfoHeaders();
        return this.queryBusinessCodeInfoWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>全渠道AI表格业务信息</p>
     * 
     * @param request QueryNotableInfoRequest
     * @param headers QueryNotableInfoHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryNotableInfoResponse
     */
    public QueryNotableInfoResponse queryNotableInfoWithOptions(QueryNotableInfoRequest request, QueryNotableInfoHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.sceneCode)) {
            query.put("sceneCode", request.sceneCode);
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
            new TeaPair("action", "QueryNotableInfo"),
            new TeaPair("version", "aiGlobalEC_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/aiGlobalEC/omniChannel/notable"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryNotableInfoResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>全渠道AI表格业务信息</p>
     * 
     * @param request QueryNotableInfoRequest
     * @return QueryNotableInfoResponse
     */
    public QueryNotableInfoResponse queryNotableInfo(QueryNotableInfoRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryNotableInfoHeaders headers = new QueryNotableInfoHeaders();
        return this.queryNotableInfoWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>平台店铺授权回调</p>
     * 
     * @param request TiktokShopAuthCallbackRequest
     * @param headers TiktokShopAuthCallbackHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return TiktokShopAuthCallbackResponse
     */
    public TiktokShopAuthCallbackResponse tiktokShopAuthCallbackWithOptions(TiktokShopAuthCallbackRequest request, TiktokShopAuthCallbackHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.sellerType)) {
            body.put("sellerType", request.sellerType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.shopId)) {
            body.put("shopId", request.shopId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.shopName)) {
            body.put("shopName", request.shopName);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.shopRegion)) {
            body.put("shopRegion", request.shopRegion);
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
            new TeaPair("action", "TiktokShopAuthCallback"),
            new TeaPair("version", "aiGlobalEC_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/aiGlobalEC/omniChannel/tiktok/shop/authCallback"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new TiktokShopAuthCallbackResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>平台店铺授权回调</p>
     * 
     * @param request TiktokShopAuthCallbackRequest
     * @return TiktokShopAuthCallbackResponse
     */
    public TiktokShopAuthCallbackResponse tiktokShopAuthCallback(TiktokShopAuthCallbackRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        TiktokShopAuthCallbackHeaders headers = new TiktokShopAuthCallbackHeaders();
        return this.tiktokShopAuthCallbackWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>全渠道运营Tiktok的Webhook信息写入</p>
     * 
     * @param request TiktokWebhookProcessRequest
     * @param headers TiktokWebhookProcessHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return TiktokWebhookProcessResponse
     */
    public TiktokWebhookProcessResponse tiktokWebhookProcessWithOptions(TiktokWebhookProcessRequest request, TiktokWebhookProcessHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.tiktokContentJsonString)) {
            body.put("tiktokContentJsonString", request.tiktokContentJsonString);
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
            new TeaPair("action", "TiktokWebhookProcess"),
            new TeaPair("version", "aiGlobalEC_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/aiGlobalEC/omniChannel/tiktok/webhook/process"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new TiktokWebhookProcessResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>全渠道运营Tiktok的Webhook信息写入</p>
     * 
     * @param request TiktokWebhookProcessRequest
     * @return TiktokWebhookProcessResponse
     */
    public TiktokWebhookProcessResponse tiktokWebhookProcess(TiktokWebhookProcessRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        TiktokWebhookProcessHeaders headers = new TiktokWebhookProcessHeaders();
        return this.tiktokWebhookProcessWithOptions(request, headers, runtime);
    }
}
