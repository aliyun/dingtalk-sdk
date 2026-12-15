// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontract_1_0.models;

import com.aliyun.tea.*;

public class CreateTemplateSignFlowResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public CreateTemplateSignFlowResponseBody body;

    public static CreateTemplateSignFlowResponse build(java.util.Map<String, ?> map) throws Exception {
        CreateTemplateSignFlowResponse self = new CreateTemplateSignFlowResponse();
        return TeaModel.build(map, self);
    }

    public CreateTemplateSignFlowResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public CreateTemplateSignFlowResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public CreateTemplateSignFlowResponse setBody(CreateTemplateSignFlowResponseBody body) {
        this.body = body;
        return this;
    }
    public CreateTemplateSignFlowResponseBody getBody() {
        return this.body;
    }

}
