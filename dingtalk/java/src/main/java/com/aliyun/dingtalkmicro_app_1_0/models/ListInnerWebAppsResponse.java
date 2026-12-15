// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkmicro_app_1_0.models;

import com.aliyun.tea.*;

public class ListInnerWebAppsResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public ListInnerWebAppsResponseBody body;

    public static ListInnerWebAppsResponse build(java.util.Map<String, ?> map) throws Exception {
        ListInnerWebAppsResponse self = new ListInnerWebAppsResponse();
        return TeaModel.build(map, self);
    }

    public ListInnerWebAppsResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public ListInnerWebAppsResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public ListInnerWebAppsResponse setBody(ListInnerWebAppsResponseBody body) {
        this.body = body;
        return this;
    }
    public ListInnerWebAppsResponseBody getBody() {
        return this.body;
    }

}
