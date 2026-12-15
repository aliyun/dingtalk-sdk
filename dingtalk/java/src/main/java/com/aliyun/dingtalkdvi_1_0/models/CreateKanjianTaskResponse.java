// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class CreateKanjianTaskResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public CreateKanjianTaskResponseBody body;

    public static CreateKanjianTaskResponse build(java.util.Map<String, ?> map) throws Exception {
        CreateKanjianTaskResponse self = new CreateKanjianTaskResponse();
        return TeaModel.build(map, self);
    }

    public CreateKanjianTaskResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public CreateKanjianTaskResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public CreateKanjianTaskResponse setBody(CreateKanjianTaskResponseBody body) {
        this.body = body;
        return this;
    }
    public CreateKanjianTaskResponseBody getBody() {
        return this.body;
    }

}
