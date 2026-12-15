// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcard_1_0.models;

import com.aliyun.tea.*;

public class UpdateAICardResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public UpdateAICardResponseBody body;

    public static UpdateAICardResponse build(java.util.Map<String, ?> map) throws Exception {
        UpdateAICardResponse self = new UpdateAICardResponse();
        return TeaModel.build(map, self);
    }

    public UpdateAICardResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public UpdateAICardResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public UpdateAICardResponse setBody(UpdateAICardResponseBody body) {
        this.body = body;
        return this;
    }
    public UpdateAICardResponseBody getBody() {
        return this.body;
    }

}
