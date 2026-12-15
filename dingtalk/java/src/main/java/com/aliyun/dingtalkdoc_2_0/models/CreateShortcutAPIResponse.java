// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdoc_2_0.models;

import com.aliyun.tea.*;

public class CreateShortcutAPIResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public CreateShortcutAPIResponseBody body;

    public static CreateShortcutAPIResponse build(java.util.Map<String, ?> map) throws Exception {
        CreateShortcutAPIResponse self = new CreateShortcutAPIResponse();
        return TeaModel.build(map, self);
    }

    public CreateShortcutAPIResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public CreateShortcutAPIResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public CreateShortcutAPIResponse setBody(CreateShortcutAPIResponseBody body) {
        this.body = body;
        return this;
    }
    public CreateShortcutAPIResponseBody getBody() {
        return this.body;
    }

}
