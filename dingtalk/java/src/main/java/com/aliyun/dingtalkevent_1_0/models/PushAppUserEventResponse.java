// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkevent_1_0.models;

import com.aliyun.tea.*;

public class PushAppUserEventResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public PushAppUserEventResponseBody body;

    public static PushAppUserEventResponse build(java.util.Map<String, ?> map) throws Exception {
        PushAppUserEventResponse self = new PushAppUserEventResponse();
        return TeaModel.build(map, self);
    }

    public PushAppUserEventResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public PushAppUserEventResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public PushAppUserEventResponse setBody(PushAppUserEventResponseBody body) {
        this.body = body;
        return this;
    }
    public PushAppUserEventResponseBody getBody() {
        return this.body;
    }

}
