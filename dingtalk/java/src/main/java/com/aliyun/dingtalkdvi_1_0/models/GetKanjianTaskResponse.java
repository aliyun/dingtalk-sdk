// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class GetKanjianTaskResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public GetKanjianTaskResponseBody body;

    public static GetKanjianTaskResponse build(java.util.Map<String, ?> map) throws Exception {
        GetKanjianTaskResponse self = new GetKanjianTaskResponse();
        return TeaModel.build(map, self);
    }

    public GetKanjianTaskResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public GetKanjianTaskResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public GetKanjianTaskResponse setBody(GetKanjianTaskResponseBody body) {
        this.body = body;
        return this;
    }
    public GetKanjianTaskResponseBody getBody() {
        return this.body;
    }

}
