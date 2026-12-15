// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class GetKanjianRecordResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public GetKanjianRecordResponseBody body;

    public static GetKanjianRecordResponse build(java.util.Map<String, ?> map) throws Exception {
        GetKanjianRecordResponse self = new GetKanjianRecordResponse();
        return TeaModel.build(map, self);
    }

    public GetKanjianRecordResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public GetKanjianRecordResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public GetKanjianRecordResponse setBody(GetKanjianRecordResponseBody body) {
        this.body = body;
        return this;
    }
    public GetKanjianRecordResponseBody getBody() {
        return this.body;
    }

}
