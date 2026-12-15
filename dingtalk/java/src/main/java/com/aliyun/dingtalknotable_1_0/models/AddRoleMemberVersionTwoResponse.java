// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalknotable_1_0.models;

import com.aliyun.tea.*;

public class AddRoleMemberVersionTwoResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public AddRoleMemberVersionTwoResponseBody body;

    public static AddRoleMemberVersionTwoResponse build(java.util.Map<String, ?> map) throws Exception {
        AddRoleMemberVersionTwoResponse self = new AddRoleMemberVersionTwoResponse();
        return TeaModel.build(map, self);
    }

    public AddRoleMemberVersionTwoResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public AddRoleMemberVersionTwoResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public AddRoleMemberVersionTwoResponse setBody(AddRoleMemberVersionTwoResponseBody body) {
        this.body = body;
        return this;
    }
    public AddRoleMemberVersionTwoResponseBody getBody() {
        return this.body;
    }

}
