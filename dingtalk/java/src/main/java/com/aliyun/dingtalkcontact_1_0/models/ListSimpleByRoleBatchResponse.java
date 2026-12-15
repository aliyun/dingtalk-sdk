// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class ListSimpleByRoleBatchResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public ListSimpleByRoleBatchResponseBody body;

    public static ListSimpleByRoleBatchResponse build(java.util.Map<String, ?> map) throws Exception {
        ListSimpleByRoleBatchResponse self = new ListSimpleByRoleBatchResponse();
        return TeaModel.build(map, self);
    }

    public ListSimpleByRoleBatchResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public ListSimpleByRoleBatchResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public ListSimpleByRoleBatchResponse setBody(ListSimpleByRoleBatchResponseBody body) {
        this.body = body;
        return this;
    }
    public ListSimpleByRoleBatchResponseBody getBody() {
        return this.body;
    }

}
