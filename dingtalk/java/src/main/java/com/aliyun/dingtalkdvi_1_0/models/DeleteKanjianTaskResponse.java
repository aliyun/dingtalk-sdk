// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class DeleteKanjianTaskResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public DeleteKanjianTaskResponseBody body;

    public static DeleteKanjianTaskResponse build(java.util.Map<String, ?> map) throws Exception {
        DeleteKanjianTaskResponse self = new DeleteKanjianTaskResponse();
        return TeaModel.build(map, self);
    }

    public DeleteKanjianTaskResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public DeleteKanjianTaskResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public DeleteKanjianTaskResponse setBody(DeleteKanjianTaskResponseBody body) {
        this.body = body;
        return this;
    }
    public DeleteKanjianTaskResponseBody getBody() {
        return this.body;
    }

}
