// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class EndMinutesResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public EndMinutesResponseBody body;

    public static EndMinutesResponse build(java.util.Map<String, ?> map) throws Exception {
        EndMinutesResponse self = new EndMinutesResponse();
        return TeaModel.build(map, self);
    }

    public EndMinutesResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public EndMinutesResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public EndMinutesResponse setBody(EndMinutesResponseBody body) {
        this.body = body;
        return this;
    }
    public EndMinutesResponseBody getBody() {
        return this.body;
    }

}
