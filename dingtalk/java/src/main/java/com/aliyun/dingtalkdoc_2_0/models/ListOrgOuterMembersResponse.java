// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdoc_2_0.models;

import com.aliyun.tea.*;

public class ListOrgOuterMembersResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public ListOrgOuterMembersResponseBody body;

    public static ListOrgOuterMembersResponse build(java.util.Map<String, ?> map) throws Exception {
        ListOrgOuterMembersResponse self = new ListOrgOuterMembersResponse();
        return TeaModel.build(map, self);
    }

    public ListOrgOuterMembersResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public ListOrgOuterMembersResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public ListOrgOuterMembersResponse setBody(ListOrgOuterMembersResponseBody body) {
        this.body = body;
        return this;
    }
    public ListOrgOuterMembersResponseBody getBody() {
        return this.body;
    }

}
