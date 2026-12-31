// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0;

import com.aliyun.tea.*;
import com.aliyun.dingtalkdvi_1_0.models.*;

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
     * <p>批量查询行业应用范围内 A1 设备绑定关系</p>
     * 
     * @param request BatchQueryA1IndustryDeviceBindingRequest
     * @param headers BatchQueryA1IndustryDeviceBindingHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return BatchQueryA1IndustryDeviceBindingResponse
     */
    public BatchQueryA1IndustryDeviceBindingResponse batchQueryA1IndustryDeviceBindingWithOptions(BatchQueryA1IndustryDeviceBindingRequest request, BatchQueryA1IndustryDeviceBindingHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.snList)) {
            body.put("snList", request.snList);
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
            new TeaPair("action", "BatchQueryA1IndustryDeviceBinding"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/a1/industry/devices/binding/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new BatchQueryA1IndustryDeviceBindingResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>批量查询行业应用范围内 A1 设备绑定关系</p>
     * 
     * @param request BatchQueryA1IndustryDeviceBindingRequest
     * @return BatchQueryA1IndustryDeviceBindingResponse
     */
    public BatchQueryA1IndustryDeviceBindingResponse batchQueryA1IndustryDeviceBinding(BatchQueryA1IndustryDeviceBindingRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        BatchQueryA1IndustryDeviceBindingHeaders headers = new BatchQueryA1IndustryDeviceBindingHeaders();
        return this.batchQueryA1IndustryDeviceBindingWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>按 userId 列表批量查询用户绑定设备的状态</p>
     * 
     * @param request BatchQueryUserDeviceStatusRequest
     * @param headers BatchQueryUserDeviceStatusHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return BatchQueryUserDeviceStatusResponse
     */
    public BatchQueryUserDeviceStatusResponse batchQueryUserDeviceStatusWithOptions(BatchQueryUserDeviceStatusRequest request, BatchQueryUserDeviceStatusHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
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
            new TeaPair("action", "BatchQueryUserDeviceStatus"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/device/batchQueryUserDeviceStatus"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new BatchQueryUserDeviceStatusResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>按 userId 列表批量查询用户绑定设备的状态</p>
     * 
     * @param request BatchQueryUserDeviceStatusRequest
     * @return BatchQueryUserDeviceStatusResponse
     */
    public BatchQueryUserDeviceStatusResponse batchQueryUserDeviceStatus(BatchQueryUserDeviceStatusRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        BatchQueryUserDeviceStatusHeaders headers = new BatchQueryUserDeviceStatusHeaders();
        return this.batchQueryUserDeviceStatusWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>批量设置设备的切客开关状态</p>
     * 
     * @param tmpReq BatchUpdateDeviceCutCustomerSwitchRequest
     * @param headers BatchUpdateDeviceCutCustomerSwitchHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return BatchUpdateDeviceCutCustomerSwitchResponse
     */
    public BatchUpdateDeviceCutCustomerSwitchResponse batchUpdateDeviceCutCustomerSwitchWithOptions(BatchUpdateDeviceCutCustomerSwitchRequest tmpReq, BatchUpdateDeviceCutCustomerSwitchHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(tmpReq);
        BatchUpdateDeviceCutCustomerSwitchShrinkRequest request = new BatchUpdateDeviceCutCustomerSwitchShrinkRequest();
        com.aliyun.openapiutil.Client.convert(tmpReq, request);
        if (!com.aliyun.teautil.Common.isUnset(tmpReq.snList)) {
            request.snListShrink = com.aliyun.openapiutil.Client.arrayToStringWithSpecifiedStyle(tmpReq.snList, "snList", "json");
        }

        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.enabled)) {
            query.put("enabled", request.enabled);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.snListShrink)) {
            query.put("snList", request.snListShrink);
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
            new TeaPair("action", "BatchUpdateDeviceCutCustomerSwitch"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/devices/cutcustomer/switch"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new BatchUpdateDeviceCutCustomerSwitchResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>批量设置设备的切客开关状态</p>
     * 
     * @param request BatchUpdateDeviceCutCustomerSwitchRequest
     * @return BatchUpdateDeviceCutCustomerSwitchResponse
     */
    public BatchUpdateDeviceCutCustomerSwitchResponse batchUpdateDeviceCutCustomerSwitch(BatchUpdateDeviceCutCustomerSwitchRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        BatchUpdateDeviceCutCustomerSwitchHeaders headers = new BatchUpdateDeviceCutCustomerSwitchHeaders();
        return this.batchUpdateDeviceCutCustomerSwitchWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>看鉴记录绑定主任务进行AI分析</p>
     * 
     * @param request BindKanjianRecordTaskRequest
     * @param headers BindKanjianRecordTaskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return BindKanjianRecordTaskResponse
     */
    public BindKanjianRecordTaskResponse bindKanjianRecordTaskWithOptions(BindKanjianRecordTaskRequest request, BindKanjianRecordTaskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.mainTaskId)) {
            body.put("mainTaskId", request.mainTaskId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.operatorUserId)) {
            body.put("operatorUserId", request.operatorUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.recordId)) {
            body.put("recordId", request.recordId);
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
            new TeaPair("action", "BindKanjianRecordTask"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/bv/kanjian/records/task"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new BindKanjianRecordTaskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>看鉴记录绑定主任务进行AI分析</p>
     * 
     * @param request BindKanjianRecordTaskRequest
     * @return BindKanjianRecordTaskResponse
     */
    public BindKanjianRecordTaskResponse bindKanjianRecordTask(BindKanjianRecordTaskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        BindKanjianRecordTaskHeaders headers = new BindKanjianRecordTaskHeaders();
        return this.bindKanjianRecordTaskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>设备录音启停控制</p>
     * 
     * @param request ControlRecordingRequest
     * @param headers ControlRecordingHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ControlRecordingResponse
     */
    public ControlRecordingResponse controlRecordingWithOptions(ControlRecordingRequest request, ControlRecordingHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.action)) {
            body.put("action", request.action);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.agree)) {
            body.put("agree", request.agree);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.outBizData)) {
            body.put("outBizData", request.outBizData);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.teamCode)) {
            body.put("teamCode", request.teamCode);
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
            new TeaPair("action", "ControlRecording"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/devices/recording/control"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ControlRecordingResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>设备录音启停控制</p>
     * 
     * @param request ControlRecordingRequest
     * @return ControlRecordingResponse
     */
    public ControlRecordingResponse controlRecording(ControlRecordingRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ControlRecordingHeaders headers = new ControlRecordingHeaders();
        return this.controlRecordingWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>创建ASR离线转写任务</p>
     * 
     * @param request CreateAsrTranscriptionRequest
     * @param headers CreateAsrTranscriptionHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateAsrTranscriptionResponse
     */
    public CreateAsrTranscriptionResponse createAsrTranscriptionWithOptions(CreateAsrTranscriptionRequest request, CreateAsrTranscriptionHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizKey)) {
            body.put("bizKey", request.bizKey);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.phrases)) {
            body.put("phrases", request.phrases);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.url)) {
            body.put("url", request.url);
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
            new TeaPair("action", "CreateAsrTranscription"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/asr/transcriptions"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateAsrTranscriptionResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>创建ASR离线转写任务</p>
     * 
     * @param request CreateAsrTranscriptionRequest
     * @return CreateAsrTranscriptionResponse
     */
    public CreateAsrTranscriptionResponse createAsrTranscription(CreateAsrTranscriptionRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateAsrTranscriptionHeaders headers = new CreateAsrTranscriptionHeaders();
        return this.createAsrTranscriptionWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>创建看鉴任务</p>
     * 
     * @param request CreateKanjianTaskRequest
     * @param headers CreateKanjianTaskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateKanjianTaskResponse
     */
    public CreateKanjianTaskResponse createKanjianTaskWithOptions(CreateKanjianTaskRequest request, CreateKanjianTaskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.adminUserIds)) {
            body.put("adminUserIds", request.adminUserIds);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.description)) {
            body.put("description", request.description);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.executorUserIds)) {
            body.put("executorUserIds", request.executorUserIds);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.name)) {
            body.put("name", request.name);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.operatorUserId)) {
            body.put("operatorUserId", request.operatorUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.reportContent)) {
            body.put("reportContent", request.reportContent);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.reportFields)) {
            body.put("reportFields", request.reportFields);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.subTasks)) {
            body.put("subTasks", request.subTasks);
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
            new TeaPair("action", "CreateKanjianTask"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/bv/kanjian/tasks"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateKanjianTaskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>创建看鉴任务</p>
     * 
     * @param request CreateKanjianTaskRequest
     * @return CreateKanjianTaskResponse
     */
    public CreateKanjianTaskResponse createKanjianTask(CreateKanjianTaskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateKanjianTaskHeaders headers = new CreateKanjianTaskHeaders();
        return this.createKanjianTaskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>创建录制计划</p>
     * 
     * @param request CreateRecordingScheduleRequest
     * @param headers CreateRecordingScheduleHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateRecordingScheduleResponse
     */
    public CreateRecordingScheduleResponse createRecordingScheduleWithOptions(CreateRecordingScheduleRequest request, CreateRecordingScheduleHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.schedules)) {
            body.put("schedules", request.schedules);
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
            new TeaPair("action", "CreateRecordingSchedule"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/devices/recording/schedules"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateRecordingScheduleResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>创建录制计划</p>
     * 
     * @param request CreateRecordingScheduleRequest
     * @return CreateRecordingScheduleResponse
     */
    public CreateRecordingScheduleResponse createRecordingSchedule(CreateRecordingScheduleRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateRecordingScheduleHeaders headers = new CreateRecordingScheduleHeaders();
        return this.createRecordingScheduleWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>创建团队</p>
     * 
     * @param request CreateTeamRequest
     * @param headers CreateTeamHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return CreateTeamResponse
     */
    public CreateTeamResponse createTeamWithOptions(CreateTeamRequest request, CreateTeamHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.adminUserIds)) {
            body.put("adminUserIds", request.adminUserIds);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.dialectCode)) {
            body.put("dialectCode", request.dialectCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.name)) {
            body.put("name", request.name);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.parentTeamCode)) {
            body.put("parentTeamCode", request.parentTeamCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sceneCodes)) {
            body.put("sceneCodes", request.sceneCodes);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.solutionCode)) {
            body.put("solutionCode", request.solutionCode);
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
            new TeaPair("action", "CreateTeam"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/teams"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new CreateTeamResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>创建团队</p>
     * 
     * @param request CreateTeamRequest
     * @return CreateTeamResponse
     */
    public CreateTeamResponse createTeam(CreateTeamRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        CreateTeamHeaders headers = new CreateTeamHeaders();
        return this.createTeamWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>删除看鉴任务</p>
     * 
     * @param request DeleteKanjianTaskRequest
     * @param headers DeleteKanjianTaskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return DeleteKanjianTaskResponse
     */
    public DeleteKanjianTaskResponse deleteKanjianTaskWithOptions(DeleteKanjianTaskRequest request, DeleteKanjianTaskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.operatorUserId)) {
            query.put("operatorUserId", request.operatorUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.taskId)) {
            query.put("taskId", request.taskId);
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
            new TeaPair("action", "DeleteKanjianTask"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/bv/kanjian/tasks"),
            new TeaPair("method", "DELETE"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new DeleteKanjianTaskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>删除看鉴任务</p>
     * 
     * @param request DeleteKanjianTaskRequest
     * @return DeleteKanjianTaskResponse
     */
    public DeleteKanjianTaskResponse deleteKanjianTask(DeleteKanjianTaskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        DeleteKanjianTaskHeaders headers = new DeleteKanjianTaskHeaders();
        return this.deleteKanjianTaskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>删除录制计划</p>
     * 
     * @param request DeleteRecordingScheduleRequest
     * @param headers DeleteRecordingScheduleHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return DeleteRecordingScheduleResponse
     */
    public DeleteRecordingScheduleResponse deleteRecordingScheduleWithOptions(String taskId, DeleteRecordingScheduleRequest request, DeleteRecordingScheduleHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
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
            new TeaPair("action", "DeleteRecordingSchedule"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/devices/recording/schedules/" + taskId + ""),
            new TeaPair("method", "DELETE"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new DeleteRecordingScheduleResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>删除录制计划</p>
     * 
     * @param request DeleteRecordingScheduleRequest
     * @return DeleteRecordingScheduleResponse
     */
    public DeleteRecordingScheduleResponse deleteRecordingSchedule(String taskId, DeleteRecordingScheduleRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        DeleteRecordingScheduleHeaders headers = new DeleteRecordingScheduleHeaders();
        return this.deleteRecordingScheduleWithOptions(taskId, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取 A1 系列企业设备当前绑定关系</p>
     * 
     * @param request GetA1DeviceBindingRequest
     * @param headers GetA1DeviceBindingHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetA1DeviceBindingResponse
     */
    public GetA1DeviceBindingResponse getA1DeviceBindingWithOptions(GetA1DeviceBindingRequest request, GetA1DeviceBindingHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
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
            new TeaPair("action", "GetA1DeviceBinding"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/a1/devices/binding/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetA1DeviceBindingResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取 A1 系列企业设备当前绑定关系</p>
     * 
     * @param request GetA1DeviceBindingRequest
     * @return GetA1DeviceBindingResponse
     */
    public GetA1DeviceBindingResponse getA1DeviceBinding(GetA1DeviceBindingRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetA1DeviceBindingHeaders headers = new GetA1DeviceBindingHeaders();
        return this.getA1DeviceBindingWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取 A1 系列企业设备详情</p>
     * 
     * @param request GetA1DeviceDetailRequest
     * @param headers GetA1DeviceDetailHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetA1DeviceDetailResponse
     */
    public GetA1DeviceDetailResponse getA1DeviceDetailWithOptions(GetA1DeviceDetailRequest request, GetA1DeviceDetailHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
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
            new TeaPair("action", "GetA1DeviceDetail"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/a1/devices/info/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetA1DeviceDetailResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取 A1 系列企业设备详情</p>
     * 
     * @param request GetA1DeviceDetailRequest
     * @return GetA1DeviceDetailResponse
     */
    public GetA1DeviceDetailResponse getA1DeviceDetail(GetA1DeviceDetailRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetA1DeviceDetailHeaders headers = new GetA1DeviceDetailHeaders();
        return this.getA1DeviceDetailWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询ASR转写结果</p>
     * 
     * @param request GetAsrTranscriptionRequest
     * @param headers GetAsrTranscriptionHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetAsrTranscriptionResponse
     */
    public GetAsrTranscriptionResponse getAsrTranscriptionWithOptions(GetAsrTranscriptionRequest request, GetAsrTranscriptionHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.taskId)) {
            query.put("taskId", request.taskId);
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
            new TeaPair("action", "GetAsrTranscription"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/asr/transcriptions"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetAsrTranscriptionResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询ASR转写结果</p>
     * 
     * @param request GetAsrTranscriptionRequest
     * @return GetAsrTranscriptionResponse
     */
    public GetAsrTranscriptionResponse getAsrTranscription(GetAsrTranscriptionRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetAsrTranscriptionHeaders headers = new GetAsrTranscriptionHeaders();
        return this.getAsrTranscriptionWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取音频文件下载地址</p>
     * 
     * @param request GetAudioFileDownloadInfoRequest
     * @param headers GetAudioFileDownloadInfoHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetAudioFileDownloadInfoResponse
     */
    public GetAudioFileDownloadInfoResponse getAudioFileDownloadInfoWithOptions(GetAudioFileDownloadInfoRequest request, GetAudioFileDownloadInfoHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.deviceType)) {
            body.put("deviceType", request.deviceType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fileId)) {
            body.put("fileId", request.fileId);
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
            new TeaPair("action", "GetAudioFileDownloadInfo"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/device/audio/download"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetAudioFileDownloadInfoResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取音频文件下载地址</p>
     * 
     * @param request GetAudioFileDownloadInfoRequest
     * @return GetAudioFileDownloadInfoResponse
     */
    public GetAudioFileDownloadInfoResponse getAudioFileDownloadInfo(GetAudioFileDownloadInfoRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetAudioFileDownloadInfoHeaders headers = new GetAudioFileDownloadInfoHeaders();
        return this.getAudioFileDownloadInfoWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取音频文件信息</p>
     * 
     * @param request GetAudioFileInfoRequest
     * @param headers GetAudioFileInfoHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetAudioFileInfoResponse
     */
    public GetAudioFileInfoResponse getAudioFileInfoWithOptions(GetAudioFileInfoRequest request, GetAudioFileInfoHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.deviceType)) {
            body.put("deviceType", request.deviceType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fileId)) {
            body.put("fileId", request.fileId);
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
            new TeaPair("action", "GetAudioFileInfo"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/device/audio/get"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetAudioFileInfoResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取音频文件信息</p>
     * 
     * @param request GetAudioFileInfoRequest
     * @return GetAudioFileInfoResponse
     */
    public GetAudioFileInfoResponse getAudioFileInfo(GetAudioFileInfoRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetAudioFileInfoHeaders headers = new GetAudioFileInfoHeaders();
        return this.getAudioFileInfoWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取音频转写信息</p>
     * 
     * @param request GetAudioTranscriptRequest
     * @param headers GetAudioTranscriptHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetAudioTranscriptResponse
     */
    public GetAudioTranscriptResponse getAudioTranscriptWithOptions(String fileId, GetAudioTranscriptRequest request, GetAudioTranscriptHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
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
            new TeaPair("action", "GetAudioTranscript"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/audio/raw/files/" + fileId + "/transcripts"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetAudioTranscriptResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取音频转写信息</p>
     * 
     * @param request GetAudioTranscriptRequest
     * @return GetAudioTranscriptResponse
     */
    public GetAudioTranscriptResponse getAudioTranscript(String fileId, GetAudioTranscriptRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetAudioTranscriptHeaders headers = new GetAudioTranscriptHeaders();
        return this.getAudioTranscriptWithOptions(fileId, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询客户数据</p>
     * 
     * @param request GetCustomerInfoRequest
     * @param headers GetCustomerInfoHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetCustomerInfoResponse
     */
    public GetCustomerInfoResponse getCustomerInfoWithOptions(GetCustomerInfoRequest request, GetCustomerInfoHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.customerId)) {
            query.put("customerId", request.customerId);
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
            new TeaPair("action", "GetCustomerInfo"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/customer"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetCustomerInfoResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询客户数据</p>
     * 
     * @param request GetCustomerInfoRequest
     * @return GetCustomerInfoResponse
     */
    public GetCustomerInfoResponse getCustomerInfo(GetCustomerInfoRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetCustomerInfoHeaders headers = new GetCustomerInfoHeaders();
        return this.getCustomerInfoWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取客户洞察信息</p>
     * 
     * @param request GetCustomerInsightRequest
     * @param headers GetCustomerInsightHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetCustomerInsightResponse
     */
    public GetCustomerInsightResponse getCustomerInsightWithOptions(GetCustomerInsightRequest request, GetCustomerInsightHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.customerId)) {
            query.put("customerId", request.customerId);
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
            new TeaPair("action", "GetCustomerInsight"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/customers/insights"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetCustomerInsightResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取客户洞察信息</p>
     * 
     * @param request GetCustomerInsightRequest
     * @return GetCustomerInsightResponse
     */
    public GetCustomerInsightResponse getCustomerInsight(GetCustomerInsightRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetCustomerInsightHeaders headers = new GetCustomerInsightHeaders();
        return this.getCustomerInsightWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询企业看鉴 BV 设备详情</p>
     * 
     * @param request GetKanjianDeviceRequest
     * @param headers GetKanjianDeviceHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetKanjianDeviceResponse
     */
    public GetKanjianDeviceResponse getKanjianDeviceWithOptions(GetKanjianDeviceRequest request, GetKanjianDeviceHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.deviceSn)) {
            query.put("deviceSn", request.deviceSn);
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
            new TeaPair("action", "GetKanjianDevice"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/bv/kanjian/devices/detail"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetKanjianDeviceResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询企业看鉴 BV 设备详情</p>
     * 
     * @param request GetKanjianDeviceRequest
     * @return GetKanjianDeviceResponse
     */
    public GetKanjianDeviceResponse getKanjianDevice(GetKanjianDeviceRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetKanjianDeviceHeaders headers = new GetKanjianDeviceHeaders();
        return this.getKanjianDeviceWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询看鉴记录详情</p>
     * 
     * @param request GetKanjianRecordRequest
     * @param headers GetKanjianRecordHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetKanjianRecordResponse
     */
    public GetKanjianRecordResponse getKanjianRecordWithOptions(GetKanjianRecordRequest request, GetKanjianRecordHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.recordId)) {
            query.put("recordId", request.recordId);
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
            new TeaPair("action", "GetKanjianRecord"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/bv/kanjian/records/detail"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetKanjianRecordResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询看鉴记录详情</p>
     * 
     * @param request GetKanjianRecordRequest
     * @return GetKanjianRecordResponse
     */
    public GetKanjianRecordResponse getKanjianRecord(GetKanjianRecordRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetKanjianRecordHeaders headers = new GetKanjianRecordHeaders();
        return this.getKanjianRecordWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询看鉴主任务详情及子任务列表</p>
     * 
     * @param request GetKanjianTaskRequest
     * @param headers GetKanjianTaskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetKanjianTaskResponse
     */
    public GetKanjianTaskResponse getKanjianTaskWithOptions(GetKanjianTaskRequest request, GetKanjianTaskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.taskId)) {
            query.put("taskId", request.taskId);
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
            new TeaPair("action", "GetKanjianTask"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/bv/kanjian/tasks/detail"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetKanjianTaskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询看鉴主任务详情及子任务列表</p>
     * 
     * @param request GetKanjianTaskRequest
     * @return GetKanjianTaskResponse
     */
    public GetKanjianTaskResponse getKanjianTask(GetKanjianTaskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetKanjianTaskHeaders headers = new GetKanjianTaskHeaders();
        return this.getKanjianTaskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取录制计划</p>
     * 
     * @param request GetRecordingScheduleRequest
     * @param headers GetRecordingScheduleHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetRecordingScheduleResponse
     */
    public GetRecordingScheduleResponse getRecordingScheduleWithOptions(String taskId, GetRecordingScheduleRequest request, GetRecordingScheduleHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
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
            new TeaPair("action", "GetRecordingSchedule"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/devices/recording/schedules/" + taskId + ""),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetRecordingScheduleResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取录制计划</p>
     * 
     * @param request GetRecordingScheduleRequest
     * @return GetRecordingScheduleResponse
     */
    public GetRecordingScheduleResponse getRecordingSchedule(String taskId, GetRecordingScheduleRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetRecordingScheduleHeaders headers = new GetRecordingScheduleHeaders();
        return this.getRecordingScheduleWithOptions(taskId, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取服务章节摘要</p>
     * 
     * @param request GetServiceChapterSummaryRequest
     * @param headers GetServiceChapterSummaryHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetServiceChapterSummaryResponse
     */
    public GetServiceChapterSummaryResponse getServiceChapterSummaryWithOptions(GetServiceChapterSummaryRequest request, GetServiceChapterSummaryHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.recordId)) {
            query.put("recordId", request.recordId);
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
            new TeaPair("action", "GetServiceChapterSummary"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/service/chapters/summary"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetServiceChapterSummaryResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取服务章节摘要</p>
     * 
     * @param request GetServiceChapterSummaryRequest
     * @return GetServiceChapterSummaryResponse
     */
    public GetServiceChapterSummaryResponse getServiceChapterSummary(GetServiceChapterSummaryRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetServiceChapterSummaryHeaders headers = new GetServiceChapterSummaryHeaders();
        return this.getServiceChapterSummaryWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取服务会话总结</p>
     * 
     * @param request GetServiceChatSummaryRequest
     * @param headers GetServiceChatSummaryHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetServiceChatSummaryResponse
     */
    public GetServiceChatSummaryResponse getServiceChatSummaryWithOptions(GetServiceChatSummaryRequest request, GetServiceChatSummaryHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.recordId)) {
            query.put("recordId", request.recordId);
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
            new TeaPair("action", "GetServiceChatSummary"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/service/chats/summary"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetServiceChatSummaryResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取服务会话总结</p>
     * 
     * @param request GetServiceChatSummaryRequest
     * @return GetServiceChatSummaryResponse
     */
    public GetServiceChatSummaryResponse getServiceChatSummary(GetServiceChatSummaryRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetServiceChatSummaryHeaders headers = new GetServiceChatSummaryHeaders();
        return this.getServiceChatSummaryWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询服务质检信息</p>
     * 
     * @param request GetServiceQualityInspectionRequest
     * @param headers GetServiceQualityInspectionHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetServiceQualityInspectionResponse
     */
    public GetServiceQualityInspectionResponse getServiceQualityInspectionWithOptions(GetServiceQualityInspectionRequest request, GetServiceQualityInspectionHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.recordId)) {
            query.put("recordId", request.recordId);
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
            new TeaPair("action", "GetServiceQualityInspection"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/service/quality-inspections"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetServiceQualityInspectionResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询服务质检信息</p>
     * 
     * @param request GetServiceQualityInspectionRequest
     * @return GetServiceQualityInspectionResponse
     */
    public GetServiceQualityInspectionResponse getServiceQualityInspection(GetServiceQualityInspectionRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetServiceQualityInspectionHeaders headers = new GetServiceQualityInspectionHeaders();
        return this.getServiceQualityInspectionWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取单条服务记录</p>
     * 
     * @param request GetServiceRecordRequest
     * @param headers GetServiceRecordHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetServiceRecordResponse
     */
    public GetServiceRecordResponse getServiceRecordWithOptions(GetServiceRecordRequest request, GetServiceRecordHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.id)) {
            query.put("id", request.id);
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
            new TeaPair("action", "GetServiceRecord"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/service-record"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetServiceRecordResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取单条服务记录</p>
     * 
     * @param request GetServiceRecordRequest
     * @return GetServiceRecordResponse
     */
    public GetServiceRecordResponse getServiceRecord(GetServiceRecordRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetServiceRecordHeaders headers = new GetServiceRecordHeaders();
        return this.getServiceRecordWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取服务记录音频转写信息</p>
     * 
     * @param request GetServiceRecordTranscriptRequest
     * @param headers GetServiceRecordTranscriptHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetServiceRecordTranscriptResponse
     */
    public GetServiceRecordTranscriptResponse getServiceRecordTranscriptWithOptions(GetServiceRecordTranscriptRequest request, GetServiceRecordTranscriptHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.id)) {
            query.put("id", request.id);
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
            new TeaPair("action", "GetServiceRecordTranscript"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/service/transcript"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetServiceRecordTranscriptResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取服务记录音频转写信息</p>
     * 
     * @param request GetServiceRecordTranscriptRequest
     * @return GetServiceRecordTranscriptResponse
     */
    public GetServiceRecordTranscriptResponse getServiceRecordTranscript(GetServiceRecordTranscriptRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetServiceRecordTranscriptHeaders headers = new GetServiceRecordTranscriptHeaders();
        return this.getServiceRecordTranscriptWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取分析方案配置</p>
     * 
     * @param request GetSolutionConfigRequest
     * @param headers GetSolutionConfigHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetSolutionConfigResponse
     */
    public GetSolutionConfigResponse getSolutionConfigWithOptions(GetSolutionConfigRequest request, GetSolutionConfigHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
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
            new TeaPair("action", "GetSolutionConfig"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/solutions/configurations"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetSolutionConfigResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取分析方案配置</p>
     * 
     * @param request GetSolutionConfigRequest
     * @return GetSolutionConfigResponse
     */
    public GetSolutionConfigResponse getSolutionConfig(GetSolutionConfigRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetSolutionConfigHeaders headers = new GetSolutionConfigHeaders();
        return this.getSolutionConfigWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取团队信息</p>
     * 
     * @param request GetTeamRequest
     * @param headers GetTeamHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetTeamResponse
     */
    public GetTeamResponse getTeamWithOptions(String teamCode, GetTeamRequest request, GetTeamHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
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
            new TeaPair("action", "GetTeam"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/teams/" + teamCode + ""),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetTeamResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取团队信息</p>
     * 
     * @param request GetTeamRequest
     * @return GetTeamResponse
     */
    public GetTeamResponse getTeam(String teamCode, GetTeamRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetTeamHeaders headers = new GetTeamHeaders();
        return this.getTeamWithOptions(teamCode, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询团队成员</p>
     * 
     * @param request GetTeamMemberRequest
     * @param headers GetTeamMemberHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetTeamMemberResponse
     */
    public GetTeamMemberResponse getTeamMemberWithOptions(String teamCode, GetTeamMemberRequest request, GetTeamMemberHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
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
            new TeaPair("action", "GetTeamMember"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/teams/" + teamCode + "/members"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetTeamMemberResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询团队成员</p>
     * 
     * @param request GetTeamMemberRequest
     * @return GetTeamMemberResponse
     */
    public GetTeamMemberResponse getTeamMember(String teamCode, GetTeamMemberRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetTeamMemberHeaders headers = new GetTeamMemberHeaders();
        return this.getTeamMemberWithOptions(teamCode, request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>获取文件转写的概要信息</p>
     * 
     * @param request GetTranscriptSummaryRequest
     * @param headers GetTranscriptSummaryHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return GetTranscriptSummaryResponse
     */
    public GetTranscriptSummaryResponse getTranscriptSummaryWithOptions(GetTranscriptSummaryRequest request, GetTranscriptSummaryHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.deviceType)) {
            query.put("deviceType", request.deviceType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.fileId)) {
            query.put("fileId", request.fileId);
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
            new TeaPair("action", "GetTranscriptSummary"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/transcripts/summary"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new GetTranscriptSummaryResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>获取文件转写的概要信息</p>
     * 
     * @param request GetTranscriptSummaryRequest
     * @return GetTranscriptSummaryResponse
     */
    public GetTranscriptSummaryResponse getTranscriptSummary(GetTranscriptSummaryRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        GetTranscriptSummaryHeaders headers = new GetTranscriptSummaryHeaders();
        return this.getTranscriptSummaryWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询 A1 系列企业设备列表</p>
     * 
     * @param request ListA1DeviceRequest
     * @param headers ListA1DeviceHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ListA1DeviceResponse
     */
    public ListA1DeviceResponse listA1DeviceWithOptions(ListA1DeviceRequest request, ListA1DeviceHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            body.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            body.put("nextToken", request.nextToken);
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
            new TeaPair("action", "ListA1Device"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/a1/devices/list"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ListA1DeviceResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询 A1 系列企业设备列表</p>
     * 
     * @param request ListA1DeviceRequest
     * @return ListA1DeviceResponse
     */
    public ListA1DeviceResponse listA1Device(ListA1DeviceRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ListA1DeviceHeaders headers = new ListA1DeviceHeaders();
        return this.listA1DeviceWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询指定绑定人在授权企业中的 A1、A2 企业版设备</p>
     * 
     * @param request ListA1IndustryUserDevicesRequest
     * @param headers ListA1IndustryUserDevicesHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ListA1IndustryUserDevicesResponse
     */
    public ListA1IndustryUserDevicesResponse listA1IndustryUserDevicesWithOptions(ListA1IndustryUserDevicesRequest request, ListA1IndustryUserDevicesHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            body.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            body.put("nextToken", request.nextToken);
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
            new TeaPair("action", "ListA1IndustryUserDevices"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/a1/industry/users/devices/query"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ListA1IndustryUserDevicesResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询指定绑定人在授权企业中的 A1、A2 企业版设备</p>
     * 
     * @param request ListA1IndustryUserDevicesRequest
     * @return ListA1IndustryUserDevicesResponse
     */
    public ListA1IndustryUserDevicesResponse listA1IndustryUserDevices(ListA1IndustryUserDevicesRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ListA1IndustryUserDevicesHeaders headers = new ListA1IndustryUserDevicesHeaders();
        return this.listA1IndustryUserDevicesWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询客户列表</p>
     * 
     * @param request ListCustomerRequest
     * @param headers ListCustomerHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ListCustomerResponse
     */
    public ListCustomerResponse listCustomerWithOptions(ListCustomerRequest request, ListCustomerHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.endTime)) {
            query.put("endTime", request.endTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.ownerUserId)) {
            query.put("ownerUserId", request.ownerUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.startTime)) {
            query.put("startTime", request.startTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.teamCode)) {
            query.put("teamCode", request.teamCode);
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
            new TeaPair("action", "ListCustomer"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/customers"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ListCustomerResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询客户列表</p>
     * 
     * @param request ListCustomerRequest
     * @return ListCustomerResponse
     */
    public ListCustomerResponse listCustomer(ListCustomerRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ListCustomerHeaders headers = new ListCustomerHeaders();
        return this.listCustomerWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询设备列表</p>
     * 
     * @param request ListDeviceRequest
     * @param headers ListDeviceHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ListDeviceResponse
     */
    public ListDeviceResponse listDeviceWithOptions(ListDeviceRequest request, ListDeviceHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sn)) {
            query.put("sn", request.sn);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.teamCode)) {
            query.put("teamCode", request.teamCode);
        }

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
            new TeaPair("action", "ListDevice"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/devices"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ListDeviceResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询设备列表</p>
     * 
     * @param request ListDeviceRequest
     * @return ListDeviceResponse
     */
    public ListDeviceResponse listDevice(ListDeviceRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ListDeviceHeaders headers = new ListDeviceHeaders();
        return this.listDeviceWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询设备录音时长</p>
     * 
     * @param request ListDeviceRecordingDurationRequest
     * @param headers ListDeviceRecordingDurationHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ListDeviceRecordingDurationResponse
     */
    public ListDeviceRecordingDurationResponse listDeviceRecordingDurationWithOptions(ListDeviceRecordingDurationRequest request, ListDeviceRecordingDurationHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.endTime)) {
            query.put("endTime", request.endTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sn)) {
            query.put("sn", request.sn);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.startTime)) {
            query.put("startTime", request.startTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.teamCode)) {
            query.put("teamCode", request.teamCode);
        }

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
            new TeaPair("action", "ListDeviceRecordingDuration"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/devices/recording-durations"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ListDeviceRecordingDurationResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询设备录音时长</p>
     * 
     * @param request ListDeviceRecordingDurationRequest
     * @return ListDeviceRecordingDurationResponse
     */
    public ListDeviceRecordingDurationResponse listDeviceRecordingDuration(ListDeviceRecordingDurationRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ListDeviceRecordingDurationHeaders headers = new ListDeviceRecordingDurationHeaders();
        return this.listDeviceRecordingDurationWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询看鉴 BV 设备列表</p>
     * 
     * @param request ListKanjianDevicesRequest
     * @param headers ListKanjianDevicesHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ListKanjianDevicesResponse
     */
    public ListKanjianDevicesResponse listKanjianDevicesWithOptions(ListKanjianDevicesRequest request, ListKanjianDevicesHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.cursor)) {
            query.put("cursor", request.cursor);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.pageSize)) {
            query.put("pageSize", request.pageSize);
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
            new TeaPair("action", "ListKanjianDevices"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/bv/kanjian/devices"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ListKanjianDevicesResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询看鉴 BV 设备列表</p>
     * 
     * @param request ListKanjianDevicesRequest
     * @return ListKanjianDevicesResponse
     */
    public ListKanjianDevicesResponse listKanjianDevices(ListKanjianDevicesRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ListKanjianDevicesHeaders headers = new ListKanjianDevicesHeaders();
        return this.listKanjianDevicesWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询看鉴记录列表</p>
     * 
     * @param request ListKanjianRecordsRequest
     * @param headers ListKanjianRecordsHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ListKanjianRecordsResponse
     */
    public ListKanjianRecordsResponse listKanjianRecordsWithOptions(ListKanjianRecordsRequest request, ListKanjianRecordsHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.cursor)) {
            query.put("cursor", request.cursor);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.deviceSn)) {
            query.put("deviceSn", request.deviceSn);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.endTime)) {
            query.put("endTime", request.endTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.mainTaskId)) {
            query.put("mainTaskId", request.mainTaskId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.operatorUserId)) {
            query.put("operatorUserId", request.operatorUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.pageSize)) {
            query.put("pageSize", request.pageSize);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.source)) {
            query.put("source", request.source);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.startTime)) {
            query.put("startTime", request.startTime);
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
            new TeaPair("action", "ListKanjianRecords"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/bv/kanjian/records"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ListKanjianRecordsResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询看鉴记录列表</p>
     * 
     * @param request ListKanjianRecordsRequest
     * @return ListKanjianRecordsResponse
     */
    public ListKanjianRecordsResponse listKanjianRecords(ListKanjianRecordsRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ListKanjianRecordsHeaders headers = new ListKanjianRecordsHeaders();
        return this.listKanjianRecordsWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询看鉴任务列表</p>
     * 
     * @param request ListKanjianTasksRequest
     * @param headers ListKanjianTasksHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ListKanjianTasksResponse
     */
    public ListKanjianTasksResponse listKanjianTasksWithOptions(ListKanjianTasksRequest request, ListKanjianTasksHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.cursor)) {
            query.put("cursor", request.cursor);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.pageSize)) {
            query.put("pageSize", request.pageSize);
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
            new TeaPair("action", "ListKanjianTasks"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/bv/kanjian/tasks"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ListKanjianTasksResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询看鉴任务列表</p>
     * 
     * @param request ListKanjianTasksRequest
     * @return ListKanjianTasksResponse
     */
    public ListKanjianTasksResponse listKanjianTasks(ListKanjianTasksRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ListKanjianTasksHeaders headers = new ListKanjianTasksHeaders();
        return this.listKanjianTasksWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询服务记录</p>
     * 
     * @param request ListServiceRecordRequest
     * @param headers ListServiceRecordHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ListServiceRecordResponse
     */
    public ListServiceRecordResponse listServiceRecordWithOptions(ListServiceRecordRequest request, ListServiceRecordHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.customerId)) {
            query.put("customerId", request.customerId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.endTime)) {
            query.put("endTime", request.endTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.orderNo)) {
            query.put("orderNo", request.orderNo);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.startTime)) {
            query.put("startTime", request.startTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.teamCode)) {
            query.put("teamCode", request.teamCode);
        }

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
            new TeaPair("action", "ListServiceRecord"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/service-records"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ListServiceRecordResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询服务记录</p>
     * 
     * @param request ListServiceRecordRequest
     * @return ListServiceRecordResponse
     */
    public ListServiceRecordResponse listServiceRecord(ListServiceRecordRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ListServiceRecordHeaders headers = new ListServiceRecordHeaders();
        return this.listServiceRecordWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询服务记录待办列表</p>
     * 
     * @param request ListServiceTodoRequest
     * @param headers ListServiceTodoHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ListServiceTodoResponse
     */
    public ListServiceTodoResponse listServiceTodoWithOptions(ListServiceTodoRequest request, ListServiceTodoHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.recordId)) {
            query.put("recordId", request.recordId);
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
            new TeaPair("action", "ListServiceTodo"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/service-todos"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ListServiceTodoResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询服务记录待办列表</p>
     * 
     * @param request ListServiceTodoRequest
     * @return ListServiceTodoResponse
     */
    public ListServiceTodoResponse listServiceTodo(ListServiceTodoRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ListServiceTodoHeaders headers = new ListServiceTodoHeaders();
        return this.listServiceTodoWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询团队列表</p>
     * 
     * @param request ListTeamRequest
     * @param headers ListTeamHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ListTeamResponse
     */
    public ListTeamResponse listTeamWithOptions(ListTeamRequest request, ListTeamHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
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
            new TeaPair("action", "ListTeam"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/teams"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ListTeamResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询团队列表</p>
     * 
     * @param request ListTeamRequest
     * @return ListTeamResponse
     */
    public ListTeamResponse listTeam(ListTeamRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ListTeamHeaders headers = new ListTeamHeaders();
        return this.listTeamWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>团队成员管理</p>
     * 
     * @param request ManageTeamMemberRequest
     * @param headers ManageTeamMemberHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return ManageTeamMemberResponse
     */
    public ManageTeamMemberResponse manageTeamMemberWithOptions(ManageTeamMemberRequest request, ManageTeamMemberHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.addMembers)) {
            body.put("addMembers", request.addMembers);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.removeMembers)) {
            body.put("removeMembers", request.removeMembers);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.teamCode)) {
            body.put("teamCode", request.teamCode);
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
            new TeaPair("action", "ManageTeamMember"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/teams/members"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new ManageTeamMemberResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>团队成员管理</p>
     * 
     * @param request ManageTeamMemberRequest
     * @return ManageTeamMemberResponse
     */
    public ManageTeamMemberResponse manageTeamMember(ManageTeamMemberRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        ManageTeamMemberHeaders headers = new ManageTeamMemberHeaders();
        return this.manageTeamMemberWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>分页拉取看鉴记录的关键识别结果</p>
     * 
     * @param request PageKanjianRecordAnalysisRequest
     * @param headers PageKanjianRecordAnalysisHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return PageKanjianRecordAnalysisResponse
     */
    public PageKanjianRecordAnalysisResponse pageKanjianRecordAnalysisWithOptions(PageKanjianRecordAnalysisRequest request, PageKanjianRecordAnalysisHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.cursor)) {
            query.put("cursor", request.cursor);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.pageSize)) {
            query.put("pageSize", request.pageSize);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.recordId)) {
            query.put("recordId", request.recordId);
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
            new TeaPair("action", "PageKanjianRecordAnalysis"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/bv/kanjian/records/analysis"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new PageKanjianRecordAnalysisResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>分页拉取看鉴记录的关键识别结果</p>
     * 
     * @param request PageKanjianRecordAnalysisRequest
     * @return PageKanjianRecordAnalysisResponse
     */
    public PageKanjianRecordAnalysisResponse pageKanjianRecordAnalysis(PageKanjianRecordAnalysisRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        PageKanjianRecordAnalysisHeaders headers = new PageKanjianRecordAnalysisHeaders();
        return this.pageKanjianRecordAnalysisWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>分页拉取看鉴记录的过程记录结果</p>
     * 
     * @param request PageKanjianRecordProcessRequest
     * @param headers PageKanjianRecordProcessHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return PageKanjianRecordProcessResponse
     */
    public PageKanjianRecordProcessResponse pageKanjianRecordProcessWithOptions(PageKanjianRecordProcessRequest request, PageKanjianRecordProcessHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.cursor)) {
            query.put("cursor", request.cursor);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.pageSize)) {
            query.put("pageSize", request.pageSize);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.recordId)) {
            query.put("recordId", request.recordId);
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
            new TeaPair("action", "PageKanjianRecordProcess"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/bv/kanjian/records/process"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new PageKanjianRecordProcessResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>分页拉取看鉴记录的过程记录结果</p>
     * 
     * @param request PageKanjianRecordProcessRequest
     * @return PageKanjianRecordProcessResponse
     */
    public PageKanjianRecordProcessResponse pageKanjianRecordProcess(PageKanjianRecordProcessRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        PageKanjianRecordProcessHeaders headers = new PageKanjianRecordProcessHeaders();
        return this.pageKanjianRecordProcessWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询asr结果</p>
     * 
     * @param request QueryAsrTaskRequest
     * @param headers QueryAsrTaskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryAsrTaskResponse
     */
    public QueryAsrTaskResponse queryAsrTaskWithOptions(QueryAsrTaskRequest request, QueryAsrTaskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.taskId)) {
            query.put("taskId", request.taskId);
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
            new TeaPair("action", "QueryAsrTask"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/asr/query"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryAsrTaskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询asr结果</p>
     * 
     * @param request QueryAsrTaskRequest
     * @return QueryAsrTaskResponse
     */
    public QueryAsrTaskResponse queryAsrTask(QueryAsrTaskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryAsrTaskHeaders headers = new QueryAsrTaskHeaders();
        return this.queryAsrTaskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询指定设备的音频文件列表</p>
     * 
     * @param request QueryAudioFileRequest
     * @param headers QueryAudioFileHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryAudioFileResponse
     */
    public QueryAudioFileResponse queryAudioFileWithOptions(QueryAudioFileRequest request, QueryAudioFileHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.deviceType)) {
            body.put("deviceType", request.deviceType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.endTimestamp)) {
            body.put("endTimestamp", request.endTimestamp);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            body.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            body.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sn)) {
            body.put("sn", request.sn);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.startTimestamp)) {
            body.put("startTimestamp", request.startTimestamp);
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
            new TeaPair("action", "QueryAudioFile"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/device/audio/list"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryAudioFileResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询指定设备的音频文件列表</p>
     * 
     * @param request QueryAudioFileRequest
     * @return QueryAudioFileResponse
     */
    public QueryAudioFileResponse queryAudioFile(QueryAudioFileRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryAudioFileHeaders headers = new QueryAudioFileHeaders();
        return this.queryAudioFileWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>批量获取设备详情</p>
     * 
     * @param request QueryDeviceDetailRequest
     * @param headers QueryDeviceDetailHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryDeviceDetailResponse
     */
    public QueryDeviceDetailResponse queryDeviceDetailWithOptions(QueryDeviceDetailRequest request, QueryDeviceDetailHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.deviceType)) {
            body.put("deviceType", request.deviceType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.snList)) {
            body.put("snList", request.snList);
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
            new TeaPair("action", "QueryDeviceDetail"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/device/list"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryDeviceDetailResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>批量获取设备详情</p>
     * 
     * @param request QueryDeviceDetailRequest
     * @return QueryDeviceDetailResponse
     */
    public QueryDeviceDetailResponse queryDeviceDetail(QueryDeviceDetailRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryDeviceDetailHeaders headers = new QueryDeviceDetailHeaders();
        return this.queryDeviceDetailWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询设备属性</p>
     * 
     * @param request QueryDeviceStatusRequest
     * @param headers QueryDeviceStatusHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryDeviceStatusResponse
     */
    public QueryDeviceStatusResponse queryDeviceStatusWithOptions(QueryDeviceStatusRequest request, QueryDeviceStatusHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.deviceType)) {
            body.put("deviceType", request.deviceType);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.snList)) {
            body.put("snList", request.snList);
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
            new TeaPair("action", "QueryDeviceStatus"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/device/status"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryDeviceStatusResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询设备属性</p>
     * 
     * @param request QueryDeviceStatusRequest
     * @return QueryDeviceStatusResponse
     */
    public QueryDeviceStatusResponse queryDeviceStatus(QueryDeviceStatusRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryDeviceStatusHeaders headers = new QueryDeviceStatusHeaders();
        return this.queryDeviceStatusWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>根据听记ID获取A1音频文件信息</p>
     * 
     * @param request QueryFileInfoByMinutesIdRequest
     * @param headers QueryFileInfoByMinutesIdHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryFileInfoByMinutesIdResponse
     */
    public QueryFileInfoByMinutesIdResponse queryFileInfoByMinutesIdWithOptions(QueryFileInfoByMinutesIdRequest request, QueryFileInfoByMinutesIdHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.minutesId)) {
            query.put("minutesId", request.minutesId);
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
            new TeaPair("action", "QueryFileInfoByMinutesId"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/audios/minutes"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryFileInfoByMinutesIdResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>根据听记ID获取A1音频文件信息</p>
     * 
     * @param request QueryFileInfoByMinutesIdRequest
     * @return QueryFileInfoByMinutesIdResponse
     */
    public QueryFileInfoByMinutesIdResponse queryFileInfoByMinutesId(QueryFileInfoByMinutesIdRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryFileInfoByMinutesIdHeaders headers = new QueryFileInfoByMinutesIdHeaders();
        return this.queryFileInfoByMinutesIdWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询指定设备的完整原始录音文件</p>
     * 
     * @param request QueryRawAudioFileRequest
     * @param headers QueryRawAudioFileHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryRawAudioFileResponse
     */
    public QueryRawAudioFileResponse queryRawAudioFileWithOptions(QueryRawAudioFileRequest request, QueryRawAudioFileHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.endTimestamp)) {
            query.put("endTimestamp", request.endTimestamp);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sn)) {
            query.put("sn", request.sn);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.startTimestamp)) {
            query.put("startTimestamp", request.startTimestamp);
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
            new TeaPair("action", "QueryRawAudioFile"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/audio/raw/files"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryRawAudioFileResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询指定设备的完整原始录音文件</p>
     * 
     * @param request QueryRawAudioFileRequest
     * @return QueryRawAudioFileResponse
     */
    public QueryRawAudioFileResponse queryRawAudioFile(QueryRawAudioFileRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryRawAudioFileHeaders headers = new QueryRawAudioFileHeaders();
        return this.queryRawAudioFileWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询销售洞察数据</p>
     * 
     * @param tmpReq QuerySalesInsightsRequest
     * @param headers QuerySalesInsightsHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QuerySalesInsightsResponse
     */
    public QuerySalesInsightsResponse querySalesInsightsWithOptions(QuerySalesInsightsRequest tmpReq, QuerySalesInsightsHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(tmpReq);
        QuerySalesInsightsShrinkRequest request = new QuerySalesInsightsShrinkRequest();
        com.aliyun.openapiutil.Client.convert(tmpReq, request);
        if (!com.aliyun.teautil.Common.isUnset(tmpReq.userIdList)) {
            request.userIdListShrink = com.aliyun.openapiutil.Client.arrayToStringWithSpecifiedStyle(tmpReq.userIdList, "userIdList", "json");
        }

        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.analysisDate)) {
            query.put("analysisDate", request.analysisDate);
        }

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
            new TeaPair("action", "QuerySalesInsights"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/sales/insights"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QuerySalesInsightsResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询销售洞察数据</p>
     * 
     * @param request QuerySalesInsightsRequest
     * @return QuerySalesInsightsResponse
     */
    public QuerySalesInsightsResponse querySalesInsights(QuerySalesInsightsRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QuerySalesInsightsHeaders headers = new QuerySalesInsightsHeaders();
        return this.querySalesInsightsWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>查询服务记录定位信息</p>
     * 
     * @param tmpReq QueryServiceRecordLocationRequest
     * @param headers QueryServiceRecordLocationHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryServiceRecordLocationResponse
     */
    public QueryServiceRecordLocationResponse queryServiceRecordLocationWithOptions(QueryServiceRecordLocationRequest tmpReq, QueryServiceRecordLocationHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(tmpReq);
        QueryServiceRecordLocationShrinkRequest request = new QueryServiceRecordLocationShrinkRequest();
        com.aliyun.openapiutil.Client.convert(tmpReq, request);
        if (!com.aliyun.teautil.Common.isUnset(tmpReq.recordIdList)) {
            request.recordIdListShrink = com.aliyun.openapiutil.Client.arrayToStringWithSpecifiedStyle(tmpReq.recordIdList, "recordIdList", "json");
        }

        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.locationAmountLimit)) {
            query.put("locationAmountLimit", request.locationAmountLimit);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.recordIdListShrink)) {
            query.put("recordIdList", request.recordIdListShrink);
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
            new TeaPair("action", "QueryServiceRecordLocation"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/service-record/location"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryServiceRecordLocationResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>查询服务记录定位信息</p>
     * 
     * @param request QueryServiceRecordLocationRequest
     * @return QueryServiceRecordLocationResponse
     */
    public QueryServiceRecordLocationResponse queryServiceRecordLocation(QueryServiceRecordLocationRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryServiceRecordLocationHeaders headers = new QueryServiceRecordLocationHeaders();
        return this.queryServiceRecordLocationWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询员工统计数据</p>
     * 
     * @param request QueryStaffStatisticDataRequest
     * @param headers QueryStaffStatisticDataHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryStaffStatisticDataResponse
     */
    public QueryStaffStatisticDataResponse queryStaffStatisticDataWithOptions(QueryStaffStatisticDataRequest request, QueryStaffStatisticDataHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.day)) {
            query.put("day", request.day);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.maxResults)) {
            query.put("maxResults", request.maxResults);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.nextToken)) {
            query.put("nextToken", request.nextToken);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.teamCode)) {
            query.put("teamCode", request.teamCode);
        }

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
            new TeaPair("action", "QueryStaffStatisticData"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/data/staff"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryStaffStatisticDataResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>分页查询员工统计数据</p>
     * 
     * @param request QueryStaffStatisticDataRequest
     * @return QueryStaffStatisticDataResponse
     */
    public QueryStaffStatisticDataResponse queryStaffStatisticData(QueryStaffStatisticDataRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryStaffStatisticDataHeaders headers = new QueryStaffStatisticDataHeaders();
        return this.queryStaffStatisticDataWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>批量查询用户绑定设备位置的信息</p>
     * 
     * @param tmpReq QueryUserBindDeviceLocationRequest
     * @param headers QueryUserBindDeviceLocationHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryUserBindDeviceLocationResponse
     */
    public QueryUserBindDeviceLocationResponse queryUserBindDeviceLocationWithOptions(QueryUserBindDeviceLocationRequest tmpReq, QueryUserBindDeviceLocationHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(tmpReq);
        QueryUserBindDeviceLocationShrinkRequest request = new QueryUserBindDeviceLocationShrinkRequest();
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
            new TeaPair("action", "QueryUserBindDeviceLocation"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/user/location"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryUserBindDeviceLocationResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>批量查询用户绑定设备位置的信息</p>
     * 
     * @param request QueryUserBindDeviceLocationRequest
     * @return QueryUserBindDeviceLocationResponse
     */
    public QueryUserBindDeviceLocationResponse queryUserBindDeviceLocation(QueryUserBindDeviceLocationRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryUserBindDeviceLocationHeaders headers = new QueryUserBindDeviceLocationHeaders();
        return this.queryUserBindDeviceLocationWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>根据员工 userId 查询其当前绑定设备在指定时间范围内的位置（轨迹）信息</p>
     * 
     * @param request QueryUserDeviceLocationRequest
     * @param headers QueryUserDeviceLocationHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return QueryUserDeviceLocationResponse
     */
    public QueryUserDeviceLocationResponse queryUserDeviceLocationWithOptions(QueryUserDeviceLocationRequest request, QueryUserDeviceLocationHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.endTime)) {
            query.put("endTime", request.endTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sn)) {
            query.put("sn", request.sn);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.startTime)) {
            query.put("startTime", request.startTime);
        }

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
            new TeaPair("action", "QueryUserDeviceLocation"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/device/queryUserDeviceLocation"),
            new TeaPair("method", "GET"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new QueryUserDeviceLocationResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>根据员工 userId 查询其当前绑定设备在指定时间范围内的位置（轨迹）信息</p>
     * 
     * @param request QueryUserDeviceLocationRequest
     * @return QueryUserDeviceLocationResponse
     */
    public QueryUserDeviceLocationResponse queryUserDeviceLocation(QueryUserDeviceLocationRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        QueryUserDeviceLocationHeaders headers = new QueryUserDeviceLocationHeaders();
        return this.queryUserDeviceLocationWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>BV 设备开始录制</p>
     * 
     * @param request StartKanjianRecordingRequest
     * @param headers StartKanjianRecordingHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return StartKanjianRecordingResponse
     */
    public StartKanjianRecordingResponse startKanjianRecordingWithOptions(StartKanjianRecordingRequest request, StartKanjianRecordingHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.deviceSn)) {
            body.put("deviceSn", request.deviceSn);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.mainTaskId)) {
            body.put("mainTaskId", request.mainTaskId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.operatorUserId)) {
            body.put("operatorUserId", request.operatorUserId);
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
            new TeaPair("body", com.aliyun.openapiutil.Client.parseToMap(body))
        ));
        com.aliyun.teaopenapi.models.Params params = com.aliyun.teaopenapi.models.Params.build(TeaConverter.buildMap(
            new TeaPair("action", "StartKanjianRecording"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/bv/kanjian/recordings/start"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new StartKanjianRecordingResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>BV 设备开始录制</p>
     * 
     * @param request StartKanjianRecordingRequest
     * @return StartKanjianRecordingResponse
     */
    public StartKanjianRecordingResponse startKanjianRecording(StartKanjianRecordingRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        StartKanjianRecordingHeaders headers = new StartKanjianRecordingHeaders();
        return this.startKanjianRecordingWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>BV 设备结束录制</p>
     * 
     * @param request StopKanjianRecordingRequest
     * @param headers StopKanjianRecordingHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return StopKanjianRecordingResponse
     */
    public StopKanjianRecordingResponse stopKanjianRecordingWithOptions(StopKanjianRecordingRequest request, StopKanjianRecordingHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.operatorUserId)) {
            body.put("operatorUserId", request.operatorUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sessionId)) {
            body.put("sessionId", request.sessionId);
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
            new TeaPair("action", "StopKanjianRecording"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/bv/kanjian/recordings/stop"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new StopKanjianRecordingResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>BV 设备结束录制</p>
     * 
     * @param request StopKanjianRecordingRequest
     * @return StopKanjianRecordingResponse
     */
    public StopKanjianRecordingResponse stopKanjianRecording(StopKanjianRecordingRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        StopKanjianRecordingHeaders headers = new StopKanjianRecordingHeaders();
        return this.stopKanjianRecordingWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>提交agent异步任务</p>
     * 
     * @param request SubmitAgentTaskRequest
     * @param headers SubmitAgentTaskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SubmitAgentTaskResponse
     */
    public SubmitAgentTaskResponse submitAgentTaskWithOptions(SubmitAgentTaskRequest request, SubmitAgentTaskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.agentCode)) {
            query.put("agentCode", request.agentCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.bizIdentify)) {
            query.put("bizIdentify", request.bizIdentify);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.input)) {
            query.put("input", request.input);
        }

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
            new TeaPair("action", "SubmitAgentTask"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/agenttask/submit"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SubmitAgentTaskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>提交agent异步任务</p>
     * 
     * @param request SubmitAgentTaskRequest
     * @return SubmitAgentTaskResponse
     */
    public SubmitAgentTaskResponse submitAgentTask(SubmitAgentTaskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SubmitAgentTaskHeaders headers = new SubmitAgentTaskHeaders();
        return this.submitAgentTaskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>asr离线任务</p>
     * 
     * @param request SubmitAsrTaskRequest
     * @param headers SubmitAsrTaskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SubmitAsrTaskResponse
     */
    public SubmitAsrTaskResponse submitAsrTaskWithOptions(SubmitAsrTaskRequest request, SubmitAsrTaskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizKey)) {
            body.put("bizKey", request.bizKey);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.dentryId)) {
            body.put("dentryId", request.dentryId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.phrases)) {
            body.put("phrases", request.phrases);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sourceLanguage)) {
            body.put("sourceLanguage", request.sourceLanguage);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.spaceId)) {
            body.put("spaceId", request.spaceId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.transcription)) {
            body.put("transcription", request.transcription);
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
            new TeaPair("action", "SubmitAsrTask"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/asr/create"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SubmitAsrTaskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>asr离线任务</p>
     * 
     * @param request SubmitAsrTaskRequest
     * @return SubmitAsrTaskResponse
     */
    public SubmitAsrTaskResponse submitAsrTask(SubmitAsrTaskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SubmitAsrTaskHeaders headers = new SubmitAsrTaskHeaders();
        return this.submitAsrTaskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>提交切客数据</p>
     * 
     * @param tmpReq SubmitCustomerSplitDataRequest
     * @param headers SubmitCustomerSplitDataHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SubmitCustomerSplitDataResponse
     */
    public SubmitCustomerSplitDataResponse submitCustomerSplitDataWithOptions(SubmitCustomerSplitDataRequest tmpReq, SubmitCustomerSplitDataHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(tmpReq);
        SubmitCustomerSplitDataShrinkRequest request = new SubmitCustomerSplitDataShrinkRequest();
        com.aliyun.openapiutil.Client.convert(tmpReq, request);
        if (!com.aliyun.teautil.Common.isUnset(tmpReq.splitParams)) {
            request.splitParamsShrink = com.aliyun.openapiutil.Client.arrayToStringWithSpecifiedStyle(tmpReq.splitParams, "splitParams", "json");
        }

        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.splitParamsShrink)) {
            query.put("splitParams", request.splitParamsShrink);
        }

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
            new TeaPair("action", "SubmitCustomerSplitData"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/customersplit/submit"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SubmitCustomerSplitDataResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>提交切客数据</p>
     * 
     * @param request SubmitCustomerSplitDataRequest
     * @return SubmitCustomerSplitDataResponse
     */
    public SubmitCustomerSplitDataResponse submitCustomerSplitData(SubmitCustomerSplitDataRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SubmitCustomerSplitDataHeaders headers = new SubmitCustomerSplitDataHeaders();
        return this.submitCustomerSplitDataWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>提交视频创建看鉴记录并触发AI分析</p>
     * 
     * @param request SubmitKanjianRecordRequest
     * @param headers SubmitKanjianRecordHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return SubmitKanjianRecordResponse
     */
    public SubmitKanjianRecordResponse submitKanjianRecordWithOptions(SubmitKanjianRecordRequest request, SubmitKanjianRecordHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.bizId)) {
            body.put("bizId", request.bizId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.mainTaskId)) {
            body.put("mainTaskId", request.mainTaskId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.operatorUserId)) {
            body.put("operatorUserId", request.operatorUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.startTime)) {
            body.put("startTime", request.startTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.title)) {
            body.put("title", request.title);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.videoUrl)) {
            body.put("videoUrl", request.videoUrl);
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
            new TeaPair("action", "SubmitKanjianRecord"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/bv/kanjian/records/submit"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new SubmitKanjianRecordResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>提交视频创建看鉴记录并触发AI分析</p>
     * 
     * @param request SubmitKanjianRecordRequest
     * @return SubmitKanjianRecordResponse
     */
    public SubmitKanjianRecordResponse submitKanjianRecord(SubmitKanjianRecordRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        SubmitKanjianRecordHeaders headers = new SubmitKanjianRecordHeaders();
        return this.submitKanjianRecordWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>更新设备绑定关系</p>
     * 
     * @param request UpdateDeviceBindingRequest
     * @param headers UpdateDeviceBindingHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdateDeviceBindingResponse
     */
    public UpdateDeviceBindingResponse updateDeviceBindingWithOptions(UpdateDeviceBindingRequest request, UpdateDeviceBindingHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.action)) {
            body.put("action", request.action);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sn)) {
            body.put("sn", request.sn);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.teamCode)) {
            body.put("teamCode", request.teamCode);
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
            new TeaPair("action", "UpdateDeviceBinding"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/devices/binding/update"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdateDeviceBindingResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>更新设备绑定关系</p>
     * 
     * @param request UpdateDeviceBindingRequest
     * @return UpdateDeviceBindingResponse
     */
    public UpdateDeviceBindingResponse updateDeviceBinding(UpdateDeviceBindingRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdateDeviceBindingHeaders headers = new UpdateDeviceBindingHeaders();
        return this.updateDeviceBindingWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>更新看鉴主任务</p>
     * 
     * @param request UpdateKanjianTaskRequest
     * @param headers UpdateKanjianTaskHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdateKanjianTaskResponse
     */
    public UpdateKanjianTaskResponse updateKanjianTaskWithOptions(UpdateKanjianTaskRequest request, UpdateKanjianTaskHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.adminUserIds)) {
            body.put("adminUserIds", request.adminUserIds);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.description)) {
            body.put("description", request.description);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.executorUserIds)) {
            body.put("executorUserIds", request.executorUserIds);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.name)) {
            body.put("name", request.name);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.operatorUserId)) {
            body.put("operatorUserId", request.operatorUserId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.reportContent)) {
            body.put("reportContent", request.reportContent);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.reportFields)) {
            body.put("reportFields", request.reportFields);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.subTasks)) {
            body.put("subTasks", request.subTasks);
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
            new TeaPair("action", "UpdateKanjianTask"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/bv/kanjian/tasks"),
            new TeaPair("method", "PATCH"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdateKanjianTaskResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>更新看鉴主任务</p>
     * 
     * @param request UpdateKanjianTaskRequest
     * @return UpdateKanjianTaskResponse
     */
    public UpdateKanjianTaskResponse updateKanjianTask(UpdateKanjianTaskRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdateKanjianTaskHeaders headers = new UpdateKanjianTaskHeaders();
        return this.updateKanjianTaskWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>更新录制计划</p>
     * 
     * @param request UpdateRecordingScheduleRequest
     * @param headers UpdateRecordingScheduleHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdateRecordingScheduleResponse
     */
    public UpdateRecordingScheduleResponse updateRecordingScheduleWithOptions(UpdateRecordingScheduleRequest request, UpdateRecordingScheduleHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.endTime)) {
            body.put("endTime", request.endTime);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.startTime)) {
            body.put("startTime", request.startTime);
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
            new TeaPair("action", "UpdateRecordingSchedule"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/devices/recording/schedules"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdateRecordingScheduleResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>更新录制计划</p>
     * 
     * @param request UpdateRecordingScheduleRequest
     * @return UpdateRecordingScheduleResponse
     */
    public UpdateRecordingScheduleResponse updateRecordingSchedule(UpdateRecordingScheduleRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdateRecordingScheduleHeaders headers = new UpdateRecordingScheduleHeaders();
        return this.updateRecordingScheduleWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>修改服务记录</p>
     * 
     * @param request UpdateServiceRecordRequest
     * @param headers UpdateServiceRecordHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdateServiceRecordResponse
     */
    public UpdateServiceRecordResponse updateServiceRecordWithOptions(UpdateServiceRecordRequest request, UpdateServiceRecordHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.recordId)) {
            body.put("recordId", request.recordId);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sceneCode)) {
            body.put("sceneCode", request.sceneCode);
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
            new TeaPair("action", "UpdateServiceRecord"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/service-records/update"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdateServiceRecordResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>修改服务记录</p>
     * 
     * @param request UpdateServiceRecordRequest
     * @return UpdateServiceRecordResponse
     */
    public UpdateServiceRecordResponse updateServiceRecord(UpdateServiceRecordRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdateServiceRecordHeaders headers = new UpdateServiceRecordHeaders();
        return this.updateServiceRecordWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>批量更新服务记录约束规则</p>
     * 
     * @param tmpReq UpdateServiceRecordRestrictRequest
     * @param headers UpdateServiceRecordRestrictHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdateServiceRecordRestrictResponse
     */
    public UpdateServiceRecordRestrictResponse updateServiceRecordRestrictWithOptions(UpdateServiceRecordRestrictRequest tmpReq, UpdateServiceRecordRestrictHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(tmpReq);
        UpdateServiceRecordRestrictShrinkRequest request = new UpdateServiceRecordRestrictShrinkRequest();
        com.aliyun.openapiutil.Client.convert(tmpReq, request);
        if (!com.aliyun.teautil.Common.isUnset(tmpReq.recordIds)) {
            request.recordIdsShrink = com.aliyun.openapiutil.Client.arrayToStringWithSpecifiedStyle(tmpReq.recordIds, "recordIds", "json");
        }

        java.util.Map<String, Object> query = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.action)) {
            query.put("action", request.action);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.recordIdsShrink)) {
            query.put("recordIds", request.recordIdsShrink);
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
            new TeaPair("action", "UpdateServiceRecordRestrict"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/service/batch-update-restrict"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdateServiceRecordRestrictResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>批量更新服务记录约束规则</p>
     * 
     * @param request UpdateServiceRecordRestrictRequest
     * @return UpdateServiceRecordRestrictResponse
     */
    public UpdateServiceRecordRestrictResponse updateServiceRecordRestrict(UpdateServiceRecordRestrictRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdateServiceRecordRestrictHeaders headers = new UpdateServiceRecordRestrictHeaders();
        return this.updateServiceRecordRestrictWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>修改团队</p>
     * 
     * @param request UpdateTeamRequest
     * @param headers UpdateTeamHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return UpdateTeamResponse
     */
    public UpdateTeamResponse updateTeamWithOptions(UpdateTeamRequest request, UpdateTeamHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.dialectCode)) {
            body.put("dialectCode", request.dialectCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.name)) {
            body.put("name", request.name);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.parentTeamCode)) {
            body.put("parentTeamCode", request.parentTeamCode);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.sceneCodes)) {
            body.put("sceneCodes", request.sceneCodes);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.teamCode)) {
            body.put("teamCode", request.teamCode);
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
            new TeaPair("action", "UpdateTeam"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/teams"),
            new TeaPair("method", "PUT"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new UpdateTeamResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>修改团队</p>
     * 
     * @param request UpdateTeamRequest
     * @return UpdateTeamResponse
     */
    public UpdateTeamResponse updateTeam(UpdateTeamRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        UpdateTeamHeaders headers = new UpdateTeamHeaders();
        return this.updateTeamWithOptions(request, headers, runtime);
    }

    /**
     * <b>summary</b> : 
     * <p>asr离线任务</p>
     * 
     * @param request VideoCustomerSplitRequest
     * @param headers VideoCustomerSplitHeaders
     * @param runtime runtime options for this request RuntimeOptions
     * @return VideoCustomerSplitResponse
     */
    public VideoCustomerSplitResponse videoCustomerSplitWithOptions(VideoCustomerSplitRequest request, VideoCustomerSplitHeaders headers, com.aliyun.teautil.models.RuntimeOptions runtime) throws Exception {
        com.aliyun.teautil.Common.validateModel(request);
        java.util.Map<String, Object> body = new java.util.HashMap<>();
        if (!com.aliyun.teautil.Common.isUnset(request.customer)) {
            body.put("customer", request.customer);
        }

        if (!com.aliyun.teautil.Common.isUnset(request.segmentId)) {
            body.put("segmentId", request.segmentId);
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
            new TeaPair("action", "VideoCustomerSplit"),
            new TeaPair("version", "dvi_1.0"),
            new TeaPair("protocol", "HTTP"),
            new TeaPair("pathname", "/v1.0/dvi/service/audiosplit"),
            new TeaPair("method", "POST"),
            new TeaPair("authType", "AK"),
            new TeaPair("style", "ROA"),
            new TeaPair("reqBodyType", "none"),
            new TeaPair("bodyType", "json")
        ));
        return TeaModel.toModel(this.execute(params, req, runtime), new VideoCustomerSplitResponse());
    }

    /**
     * <b>summary</b> : 
     * <p>asr离线任务</p>
     * 
     * @param request VideoCustomerSplitRequest
     * @return VideoCustomerSplitResponse
     */
    public VideoCustomerSplitResponse videoCustomerSplit(VideoCustomerSplitRequest request) throws Exception {
        com.aliyun.teautil.models.RuntimeOptions runtime = new com.aliyun.teautil.models.RuntimeOptions();
        VideoCustomerSplitHeaders headers = new VideoCustomerSplitHeaders();
        return this.videoCustomerSplitWithOptions(request, headers, runtime);
    }
}
