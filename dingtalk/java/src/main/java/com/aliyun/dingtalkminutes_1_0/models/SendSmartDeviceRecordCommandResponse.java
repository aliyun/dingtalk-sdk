// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class SendSmartDeviceRecordCommandResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public SendSmartDeviceRecordCommandResponseBody body;

    public static SendSmartDeviceRecordCommandResponse build(java.util.Map<String, ?> map) throws Exception {
        SendSmartDeviceRecordCommandResponse self = new SendSmartDeviceRecordCommandResponse();
        return TeaModel.build(map, self);
    }

    public SendSmartDeviceRecordCommandResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public SendSmartDeviceRecordCommandResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public SendSmartDeviceRecordCommandResponse setBody(SendSmartDeviceRecordCommandResponseBody body) {
        this.body = body;
        return this;
    }
    public SendSmartDeviceRecordCommandResponseBody getBody() {
        return this.body;
    }

}
