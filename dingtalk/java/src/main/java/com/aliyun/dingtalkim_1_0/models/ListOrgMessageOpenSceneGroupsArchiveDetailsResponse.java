// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkim_1_0.models;

import com.aliyun.tea.*;

public class ListOrgMessageOpenSceneGroupsArchiveDetailsResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBody body;

    public static ListOrgMessageOpenSceneGroupsArchiveDetailsResponse build(java.util.Map<String, ?> map) throws Exception {
        ListOrgMessageOpenSceneGroupsArchiveDetailsResponse self = new ListOrgMessageOpenSceneGroupsArchiveDetailsResponse();
        return TeaModel.build(map, self);
    }

    public ListOrgMessageOpenSceneGroupsArchiveDetailsResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public ListOrgMessageOpenSceneGroupsArchiveDetailsResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public ListOrgMessageOpenSceneGroupsArchiveDetailsResponse setBody(ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBody body) {
        this.body = body;
        return this;
    }
    public ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBody getBody() {
        return this.body;
    }

}
