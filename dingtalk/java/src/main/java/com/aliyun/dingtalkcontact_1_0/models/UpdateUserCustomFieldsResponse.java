// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class UpdateUserCustomFieldsResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public UpdateUserCustomFieldsResponseBody body;

    public static UpdateUserCustomFieldsResponse build(java.util.Map<String, ?> map) throws Exception {
        UpdateUserCustomFieldsResponse self = new UpdateUserCustomFieldsResponse();
        return TeaModel.build(map, self);
    }

    public UpdateUserCustomFieldsResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public UpdateUserCustomFieldsResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public UpdateUserCustomFieldsResponse setBody(UpdateUserCustomFieldsResponseBody body) {
        this.body = body;
        return this;
    }
    public UpdateUserCustomFieldsResponseBody getBody() {
        return this.body;
    }

}
