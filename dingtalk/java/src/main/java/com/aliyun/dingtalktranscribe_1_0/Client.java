// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalktranscribe_1_0;

import com.aliyun.tea.*;
import com.aliyun.dingtalktranscribe_1_0.models.*;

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
     * <p>获取闪记任务的概要信息</p>
     * 
     * @param request GetTranscribeBriefRequest
     * @param headers GetTranscribeBriefHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetTranscribeBriefResponse
     */
    public GetTranscribeBriefResponse getTranscribeBriefWithOptions(String taskUuid, GetTranscribeBriefRequest request, GetTranscribeBriefHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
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
            new TeaPair("action", "GetTranscribeBrief"),
            new TeaPair("version", "transcribe_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/transcribe/tasks/" + taskUuid + "/briefInfos"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetTranscribeBriefResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取闪记任务的概要信息</p>
     * 
     * @param request GetTranscribeBriefRequest
     * @return GetTranscribeBriefResponse
     */
    public GetTranscribeBriefResponse getTranscribeBrief(String taskUuid, GetTranscribeBriefRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetTranscribeBriefHeaders headers = new GetTranscribeBriefHeaders();
        return this.getTranscribeBriefWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>移除指定用户对闪记任务的权限</p>
     * 
     * @param request RemovePermissionRequest
     * @param headers RemovePermissionHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return RemovePermissionResponse
     */
    public RemovePermissionResponse removePermissionWithOptions(String taskUuid, RemovePermissionRequest request, RemovePermissionHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizType)) {
            body.put("bizType", request.bizType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.members)) {
            body.put("members", request.members);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.taskCreator)) {
            body.put("taskCreator", request.taskCreator);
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
            new TeaPair("action", "RemovePermission"),
            new TeaPair("version", "transcribe_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/transcribe/tasks/" + taskUuid + "/permissions/remove"),
            new TeaPair("method", "DELETE"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new RemovePermissionResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>移除指定用户对闪记任务的权限</p>
     * 
     * @param request RemovePermissionRequest
     * @return RemovePermissionResponse
     */
    public RemovePermissionResponse removePermission(String taskUuid, RemovePermissionRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        RemovePermissionHeaders headers = new RemovePermissionHeaders();
        return this.removePermissionWithOptions(taskUuid, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>针对指定的闪记，修改或者授予指定用户权限</p>
     * 
     * @param request UpdatePermissionForUsersRequest
     * @param headers UpdatePermissionForUsersHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdatePermissionForUsersResponse
     */
    public UpdatePermissionForUsersResponse updatePermissionForUsersWithOptions(String taskUuid, UpdatePermissionForUsersRequest request, UpdatePermissionForUsersHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.operatorUid)) {
            query.put("operatorUid", request.operatorUid);
        }

        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizType)) {
            body.put("bizType", request.bizType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.members)) {
            body.put("members", request.members);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.taskCreator)) {
            body.put("taskCreator", request.taskCreator);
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
            new TeaPair("action", "UpdatePermissionForUsers"),
            new TeaPair("version", "transcribe_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/transcribe/tasks/" + taskUuid + "/permissions"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdatePermissionForUsersResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>针对指定的闪记，修改或者授予指定用户权限</p>
     * 
     * @param request UpdatePermissionForUsersRequest
     * @return UpdatePermissionForUsersResponse
     */
    public UpdatePermissionForUsersResponse updatePermissionForUsers(String taskUuid, UpdatePermissionForUsersRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdatePermissionForUsersHeaders headers = new UpdatePermissionForUsersHeaders();
        return this.updatePermissionForUsersWithOptions(taskUuid, request, headers, runtime);
    }
}
