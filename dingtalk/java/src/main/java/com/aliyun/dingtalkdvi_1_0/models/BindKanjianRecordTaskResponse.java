// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class BindKanjianRecordTaskResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public BindKanjianRecordTaskResponseBody body;

    public static BindKanjianRecordTaskResponse build(java.util.Map<String, ?> map) throws Exception {
        BindKanjianRecordTaskResponse self = new BindKanjianRecordTaskResponse();
        return TeaModel.build(map, self);
    }

    public BindKanjianRecordTaskResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public BindKanjianRecordTaskResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public BindKanjianRecordTaskResponse setBody(BindKanjianRecordTaskResponseBody body) {
        this.body = body;
        return this;
    }
    public BindKanjianRecordTaskResponseBody getBody() {
        return this.body;
    }

}
