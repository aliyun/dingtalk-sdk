// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcard_1_0.models;

import com.aliyun.tea.*;

public class CreateAndDeliverAICardResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public CreateAndDeliverAICardResponseBody body;

    public static CreateAndDeliverAICardResponse build(java.util.Map<String, ?> map) throws Exception {
        CreateAndDeliverAICardResponse self = new CreateAndDeliverAICardResponse();
        return TeaModel.build(map, self);
    }

    public CreateAndDeliverAICardResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public CreateAndDeliverAICardResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public CreateAndDeliverAICardResponse setBody(CreateAndDeliverAICardResponseBody body) {
        this.body = body;
        return this;
    }
    public CreateAndDeliverAICardResponseBody getBody() {
        return this.body;
    }

}
