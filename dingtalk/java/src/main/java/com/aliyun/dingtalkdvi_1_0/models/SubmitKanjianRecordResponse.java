// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class SubmitKanjianRecordResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public SubmitKanjianRecordResponseBody body;

    public static SubmitKanjianRecordResponse build(java.util.Map<String, ?> map) throws Exception {
        SubmitKanjianRecordResponse self = new SubmitKanjianRecordResponse();
        return TeaModel.build(map, self);
    }

    public SubmitKanjianRecordResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public SubmitKanjianRecordResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public SubmitKanjianRecordResponse setBody(SubmitKanjianRecordResponseBody body) {
        this.body = body;
        return this;
    }
    public SubmitKanjianRecordResponseBody getBody() {
        return this.body;
    }

}
