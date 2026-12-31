// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkim_1_0.models;

import com.aliyun.tea.*;

public class ListDigitalAvatarBindingsResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public ListDigitalAvatarBindingsResponseBody body;

    public static ListDigitalAvatarBindingsResponse build(java.util.Map<String, ?> map) throws Exception {
        ListDigitalAvatarBindingsResponse self = new ListDigitalAvatarBindingsResponse();
        return TeaModel.build(map, self);
    }

    public ListDigitalAvatarBindingsResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public ListDigitalAvatarBindingsResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public ListDigitalAvatarBindingsResponse setBody(ListDigitalAvatarBindingsResponseBody body) {
        this.body = body;
        return this;
    }
    public ListDigitalAvatarBindingsResponseBody getBody() {
        return this.body;
    }

}
