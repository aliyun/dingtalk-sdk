<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vminutes_1_0\Models\ListMinutesCollaboratorsResponseBody\groups;

use AlibabaCloud\Tea\Model;

class members extends Model
{
    /**
     * @var string
     */
    public $memberType;

    /**
     * @var string
     */
    public $name;

    /**
     * @var string
     */
    public $openConversationId;

    /**
     * @var string[]
     */
    public $roleSubResourceIds;

    /**
     * @var string
     */
    public $roleType;

    /**
     * @var string
     */
    public $unionId;
    protected $_name = [
        'memberType' => 'memberType',
        'name' => 'name',
        'openConversationId' => 'openConversationId',
        'roleSubResourceIds' => 'roleSubResourceIds',
        'roleType' => 'roleType',
        'unionId' => 'unionId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->memberType) {
            $res['memberType'] = $this->memberType;
        }
        if (null !== $this->name) {
            $res['name'] = $this->name;
        }
        if (null !== $this->openConversationId) {
            $res['openConversationId'] = $this->openConversationId;
        }
        if (null !== $this->roleSubResourceIds) {
            $res['roleSubResourceIds'] = $this->roleSubResourceIds;
        }
        if (null !== $this->roleType) {
            $res['roleType'] = $this->roleType;
        }
        if (null !== $this->unionId) {
            $res['unionId'] = $this->unionId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return members
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['memberType'])) {
            $model->memberType = $map['memberType'];
        }
        if (isset($map['name'])) {
            $model->name = $map['name'];
        }
        if (isset($map['openConversationId'])) {
            $model->openConversationId = $map['openConversationId'];
        }
        if (isset($map['roleSubResourceIds'])) {
            if (!empty($map['roleSubResourceIds'])) {
                $model->roleSubResourceIds = $map['roleSubResourceIds'];
            }
        }
        if (isset($map['roleType'])) {
            $model->roleType = $map['roleType'];
        }
        if (isset($map['unionId'])) {
            $model->unionId = $map['unionId'];
        }

        return $model;
    }
}
